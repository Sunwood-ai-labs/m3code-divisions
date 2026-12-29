type DivisionProject = { environmentId: string; id: string };
type DivisionIndex = {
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
  const seen = new Set<string>();
  for (const row of rows) {
    if (!Array.isArray(row) || !row.every(value => typeof value === "string" &&
      value.length > 0 && value.length <= 512 && value.trim() === value &&
      !/[\u0000-\u001f\u007f]/.test(value))) throw Error("Invalid entry");
    const [role, env, project, thread] = row;
    if ((role === "ceo" || role === "director") && row.length === 3) {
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
  return { workplaces, threads };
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
