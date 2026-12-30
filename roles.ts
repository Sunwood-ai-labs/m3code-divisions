type DivisionProject = { environmentId: string; id: string };
type DivisionIndex = {
  members: Map<string, DivisionMember>;
  workplaces: Map<string, "ceo" | "director">;
  threads: Map<string, "director" | "pm">;
};

function divisionKey(...parts: string[]) {
  return JSON.stringify(parts);
}

export function readDivisions(text: string): DivisionIndex {
  const rows: unknown = JSON.parse(text);
  if (!Array.isArray(rows) || rows.length > 20000) throw Error("Invalid ledger");
  const workplaces: DivisionIndex["workplaces"] = new Map();
  const threads: DivisionIndex["threads"] = new Map();
  const members: DivisionIndex["members"] = new Map();
  const seen = new Set<string>();
  for (const row of rows) {
    if (!Array.isArray(row) || !row.every(value => typeof value === "string" &&
      value.length > 0 && value.length <= 512 && value.trim() === value &&
      !/[\u0000-\u001f\u007f]/.test(value))) throw Error("Invalid entry");
    const [role, env, project, thread] = row;
    if (role === "division" && (row.length === 4 || row.length === 5)) {
      const key = divisionKey(env, project);
      const icon = divisionIcons.find(value => value === row[4]);
      if (members.has(key) || (row.length === 5 && !icon)) throw Error("Invalid membership");
      members.set(key, icon ? { name: thread, icon } : { name: thread });
    } else if ((role === "ceo" || role === "director") && row.length === 3) {
      const key = divisionKey(env, project);
      if (workplaces.has(key)) throw Error("Duplicate workspace");
      workplaces.set(key, role);
    } else if ((role === "lead" || role === "pm") && row.length === 4) {
      const id = divisionKey(env, thread);
      if (seen.has(id)) throw Error("Duplicate thread");
      seen.add(id);
      threads.set(divisionKey(env, project, thread), role === "lead" ? "director" : "pm");
    } else throw Error("Unknown entry");
  }
  return { workplaces, threads, members };
}

export function divisionWorkspace(index: DivisionIndex | null, projects: readonly DivisionProject[]) {
  if (projects.length !== 1) return undefined;
  const project = projects[0];
  return project && index?.workplaces.get(divisionKey(project.environmentId, project.id));
}

export function divisionThread(index: DivisionIndex | null, env: string, project: string, id: string) {
  return index?.threads.get(divisionKey(env, project, id));
}

type DivisionFile = { getFile(): Promise<{ size: number; arrayBuffer(): Promise<ArrayBuffer> }> };

export function watchDivisions(file: DivisionFile, live: boolean, publish: (index: DivisionIndex | null) => void) {
  let generation = 0;
  let active = true;
  const read = async () => {
    const ticket = ++generation;
    const timeout = setTimeout(() => {
      if (active && ticket === generation) {
        generation++;
        publish(null);
      }
    }, 3000);
    try {
      const snapshot = await file.getFile();
      if (snapshot.size > 2097152) throw Error("Oversized ledger");
      const bytes = await snapshot.arrayBuffer();
      if (bytes.byteLength !== snapshot.size) throw Error("Incomplete ledger");
      const index = readDivisions(new TextDecoder("utf-8", { fatal: true }).decode(bytes));
      if (active && ticket === generation) publish(index);
    } catch {
      if (active && ticket === generation) publish(null);
    } finally {
      clearTimeout(timeout);
    }
  };
  void read();
  const timer = live ? setInterval(() => void read(), 12000) : undefined;
  return () => {
    active = false;
    generation++;
    clearInterval(timer);
  };
}

const divisionIcons = ["folder", "code", "book", "boxes", "palette", "globe"] as const;
type DivisionIcon = typeof divisionIcons[number];
type DivisionMember = { name: string; icon?: DivisionIcon };

function divisionMember(index: DivisionIndex | null, projects: readonly DivisionProject[]): DivisionMember | undefined {
  const first = projects[0];
  if (!first || !index) return;
  const member = index.members.get(divisionKey(first.environmentId, first.id));
  if (member && projects.every(p => index.members.get(divisionKey(p.environmentId, p.id))?.name === member.name))
    return projects.length === 1 ? member : { name: member.name };
}

export function divisionSections<T extends { group: { memberProjects: readonly DivisionProject[] } }>(
  index: DivisionIndex | null, folders: readonly T[], closed: ReadonlySet<string>,
) {
  const board: T[] = [];
  const other: T[] = [];
  const groups = new Map<string, T[]>();
  for (const member of index?.members.values() ?? []) {
    if (!groups.has(member.name)) groups.set(member.name, []);
  }
  for (const folder of folders) {
    const projects = folder.group.memberProjects;
    const member = divisionMember(index, projects);
    if (member) groups.get(member.name)!.push(folder);
    else if (groups.size && divisionWorkspace(index, projects) === "ceo") board.push(folder);
    else other.push(folder);
  }
  const section = (name: string, entries: T[]) => ({
    name, count: entries.length, folders: name && closed.has(name) ? [] : entries,
  });
  return [
    section("", board),
    ...Array.from(groups, ([name, entries]) => section(name, entries)),
    section("", other),
  ].filter(s => s.count > 0);
}

export const divisionLayout = {
  rowHeight: 32,
  markerHeight: 16,
} as const;

export function divisionBand(role: "director" | "pm" | undefined, compact: boolean) {
  if (!role) return;
  const color = role === "director" ? "167 127 223" : "70 144 235";
  const band = "linear-gradient(rgb(" + color + " / 0.14) 0 0)";
  const mark = "linear-gradient(rgb(" + color + " / 0.82) 0 0)";
  return {
    height: compact ? divisionLayout.rowHeight : undefined,
    backgroundImage: mark + ", " + band,
    backgroundSize: "2px " + divisionLayout.markerHeight + "px, 100% 100%",
    backgroundPosition: "left center, center",
    backgroundRepeat: "no-repeat",
  };
}
