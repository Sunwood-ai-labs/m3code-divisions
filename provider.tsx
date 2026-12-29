import * as DivisionReact from "react";
import { Crown as DivisionCrown, UserRound as DivisionPerson, Star as DivisionStar } from "lucide-react";

const divisionFlags = new Set("OPTIONS".split(","));
const DivisionContext = DivisionReact.createContext<DivisionIndex | null>(null);

export function DivisionProvider({ children }: { children: DivisionReact.ReactNode }) {
  const [file, setFile] = DivisionReact.useState<DivisionFile | null>(null);
  const [index, setIndex] = DivisionReact.useState<DivisionIndex | null>(null);
  const [failed, setFailed] = DivisionReact.useState(false);
  DivisionReact.useEffect(() => {
    if (!file) return;
    return watchDivisions(file, divisionFlags.has("ledger"), value => {
      setIndex(value);
      setFailed(value === null);
    });
  }, [file]);
  const choose = async () => {
    setIndex(null);
    setFailed(false);
    if (file) {
      setFile(null);
      return;
    }
    try {
      const picker = window as unknown as { showOpenFilePicker(options: { multiple: false }): Promise<DivisionFile[]> };
      const [next] = await picker.showOpenFilePicker({ multiple: false });
      if (!next) throw Error("No file");
      setFile(next);
    } catch {
      setFailed(true);
    }
  };
  return <DivisionContext.Provider value={index}>
    <button type="button" className="shrink-0 px-2 py-1 text-xs" onClick={() => void choose()}>
      {file ? "Disconnect roles" : "Open local roles"}
      {failed ? " · unavailable" : ""}
    </button>
    {children}
  </DivisionContext.Provider>;
}

export function DivisionWorkspaceIcon({ group, className }: {
  group: ProjectFaviconProject & { memberProjects: readonly DivisionProject[] };
  className: string;
}) {
  const role = divisionWorkspace(DivisionReact.useContext(DivisionContext), group.memberProjects);
  if (role === "ceo" && divisionFlags.has("crown"))
    return <DivisionCrown aria-label="CEO" className={className + " text-amber-500"} />;
  if (role === "director" && divisionFlags.has("director"))
    return <span role="img" aria-label="Director" className={className + " relative inline-flex text-purple-500"}>
      <DivisionPerson aria-hidden className="size-full" />
      <DivisionStar aria-hidden className="absolute -right-1 -top-0.5 size-2.5 fill-current" />
    </span>;
  return <ProjectFavicon project={group} className={className} />;
}

export function useDivisionStripe(env: string, project: string, id: string) {
  const role = divisionThread(DivisionReact.useContext(DivisionContext), env, project, id);
  const color = role === "director" && divisionFlags.has("purple") ? "#a855f7"
    : role === "pm" && divisionFlags.has("blue") ? "#2583eb" : undefined;
  return color ? { borderInlineStart: "3px solid " + color } : undefined;
}
