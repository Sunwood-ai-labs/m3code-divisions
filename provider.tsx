import * as DivisionReact from "react";
import {
  Crown as DivisionCrown, UserRound as DivisionPerson, Star as DivisionStar,
  Folder as DivisionFolder, CodeXml, BookOpen, Boxes, Palette, Globe,
  ChevronDown as DivisionChevron, FileJson, FileX, Unplug,
} from "lucide-react";

const divisionFlags = new Set("OPTIONS".split(","));
const DivisionContext = DivisionReact.createContext<DivisionIndex | null>(null);
type DivisionSource = { handle: DivisionFile; live: boolean };
const DivisionControl = DivisionReact.createContext<DivisionReact.ReactNode>(null);

export function DivisionProvider({ children }: { children: DivisionReact.ReactNode }) {
  const [source, setSource] = DivisionReact.useState<DivisionSource | null>(null);
  const [index, setIndex] = DivisionReact.useState<DivisionIndex | null>(null);
  const [failed, setFailed] = DivisionReact.useState(false);
  const input = DivisionReact.useRef<HTMLInputElement>(null);
  DivisionReact.useEffect(() => {
    if (!source) return;
    return watchDivisions(source.handle, source.live && divisionFlags.has("ledger"), value => {
      setIndex(value);
      setFailed(value === null);
    });
  }, [source]);
  const choose = async () => {
    setFailed(false);
    if (source) {
      setIndex(null);
      setSource(null);
      return;
    }
    const picker = window as unknown as { showOpenFilePicker?: (options: { multiple: false }) => Promise<DivisionFile[]> };
    if (!picker.showOpenFilePicker) {
      input.current?.click();
      return;
    }
    try {
      const [handle] = await picker.showOpenFilePicker({ multiple: false });
      if (handle) setSource({ handle, live: true });
    } catch (error) {
      if (!(error instanceof DOMException && error.name === "AbortError")) setFailed(true);
    }
  };
  const label = (source ? "Disconnect roles" : "Open local roles") + (failed ? " · unavailable" : "");
  const Icon = failed ? FileX : source ? Unplug : FileJson;
  const control = <>
    <input ref={input} hidden type="file" accept=".json,application/json" onChange={event => {
      const file = event.currentTarget.files?.[0];
      event.currentTarget.value = "";
      if (file) setSource({ handle: { getFile: async () => file }, live: false });
    }} />
    <button type="button" className="inline-flex size-7 shrink-0 items-center justify-center rounded-md hover:bg-sidebar-row-hover"
      title={label} aria-label={label} onClick={() => void choose()}>
      <Icon aria-hidden className={failed ? "size-4 text-error" : "size-4"} />
    </button>
  </>;
  return <DivisionControl.Provider value={control}>
    <DivisionContext.Provider value={source ? index : null}>
      {children}
    </DivisionContext.Provider>
  </DivisionControl.Provider>;
}

export function DivisionPicker() {
  return DivisionReact.useContext(DivisionControl);
}

export function useDivisionFolders<T extends { group: { memberProjects: readonly DivisionProject[] } }>(
  folders: readonly T[] | null,
) {
  const index = DivisionReact.useContext(DivisionContext);
  const [closed, setClosed] = DivisionReact.useState(new Set<string>());
  const sections = folders && divisionSections(index, folders, closed);
  function toggle(name: string) {
    setClosed(previous => {
      const next = new Set(previous);
      if (next.has(name)) next.delete(name);
      else next.add(name);
      return next;
    });
  }
  return { sections, toggle };
}

export function DivisionHeading({ name, count, expanded, toggle }: {
  name: string; count: number; expanded: boolean; toggle: (name: string) => void;
}) {
  return <li className="mt-3 list-none first:mt-0">
    <button type="button" aria-expanded={expanded} onClick={() => toggle(name)}
      className="flex h-7 w-full items-center gap-1.5 rounded-md px-1 text-xs font-semibold text-sidebar-muted-foreground hover:bg-sidebar-row-hover">
      <DivisionChevron aria-hidden className={expanded ? "size-3 shrink-0" : "size-3 shrink-0 -rotate-90"} />
      <span className="truncate">{name}</span>
      <span aria-hidden className="h-px min-w-3 flex-1 bg-current opacity-25" />
      <span className="tabular-nums">{count}</span>
    </button>
  </li>;
}

const divisionGlyphs = { folder: DivisionFolder, code: CodeXml, book: BookOpen, boxes: Boxes, palette: Palette, globe: Globe };

export function useDivisionMember(projects: readonly DivisionProject[]) {
  return divisionMember(DivisionReact.useContext(DivisionContext), projects);
}

export function DivisionWorkspaceIcon({ group, className }: {
  group: ProjectFaviconProject & { memberProjects: readonly DivisionProject[] };
  className: string;
}) {
  const index = DivisionReact.useContext(DivisionContext);
  const role = divisionWorkspace(index, group.memberProjects);
  if (role === "ceo" && divisionFlags.has("crown"))
    return <DivisionCrown aria-label="CEO" className={className + " text-amber-500"} />;
  if (role === "director" && divisionFlags.has("director"))
    return <span role="img" aria-label="Director" className={className + " relative inline-flex text-purple-500"}>
      <DivisionPerson aria-hidden className="size-full" />
      <DivisionStar aria-hidden className="absolute -right-1 -top-0.5 size-2.5 fill-current" />
    </span>;
  const icon = divisionMember(index, group.memberProjects)?.icon;
  if (icon) {
    const Glyph = divisionGlyphs[icon];
    return <Glyph aria-hidden className={className} />;
  }
  return <ProjectFavicon project={group} className={className} />;
}

export function useDivisionStripe(env: string, project: string, id: string, compact: boolean) {
  const role = divisionThread(DivisionReact.useContext(DivisionContext), env, project, id);
  if (role === "director" && !divisionFlags.has("purple")) return;
  if (role === "pm" && !divisionFlags.has("blue")) return;
  return divisionBand(role, compact);
}
