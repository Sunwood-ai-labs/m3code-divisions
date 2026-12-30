import argparse
import hashlib
import os
from pathlib import Path
import stat

ROW = Path("apps/web/src/components/sidebar/SidebarThreadRow.tsx")
BASE = "daf73fe229c5899ed549c8a52f15f62de61a53949658cea342846e0e0051b9f6"
FEATURES = ("crown", "director", "purple", "status", "blue", "ledger")


def guard(root, relative=ROW):
    if not root.is_absolute() or ".." in root.parts or root == root.parent:
        raise ValueError("expected an absolute project directory")
    if os.name == "nt" and (root.drive.startswith("\\") or any(
        ":" in x or x.endswith((" ", ".")) or Path(x).is_reserved()
        for x in root.parts[1:]
    )):
        raise ValueError("unsupported project path")
    path = root / relative
    for part in reversed(path.parents):
        s = part.lstat()
        if not stat.S_ISDIR(s.st_mode) or getattr(s, "st_file_attributes", 0) & 1024:
            raise ValueError("unsafe directory")
    s = path.lstat()
    if not stat.S_ISREG(s.st_mode) or s.st_nlink != 1 or getattr(s, "st_file_attributes", 0) & 1024:
        raise ValueError("unsafe file")
    return s


UI = ROW.parent.parent
ICON = UI / "ProjectFavicon.tsx"
BAR = UI / "Sidebar.tsx"
FOLDER = ROW.parent / "SidebarProjectFolderHeader.tsx"
HASHES = {
    ROW: BASE,
    ICON: "a3ad3647acf055ba14a8aed2b88c487f2efb649777d5ce5fb5422f568fdef646",
    BAR: "08ccaa7d29d1f7931f4d7f9aaa03ae4ce3bca7fe997dab310262eeaed039d684",
    FOLDER: "c414ffda7ee028167ec8183a1e296d59e5e0f0c1989ce99624fcce1c4cffd218",
}


def edits(relative, flags, legacy=False):
    if relative == BAR and not legacy:
        yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon, DivisionProvider, DivisionPicker, DivisionHeading, useDivisionFolders }', 1
        yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 3
        chrome = '<SidebarChromeHeader isElectron={isElectron} />'
        yield '  return (\n    <SidebarFolderDrop>', (
            f'  const sidebarChrome = {chrome};\n  return (\n    <SidebarFolderDrop>'
        ), 1
        yield '      ' + chrome, '      {!isMobile && sidebarChrome}', 1
        yield '<SidebarGroup className="z-[1]">', """<SidebarGroup className={isMobile
            ? "z-[1] grid grid-cols-[max-content_minmax(0,1fr)] items-center py-0 ps-0 [&>div:first-child]:static [&>div:first-child]:pr-1 [&>div:last-child]:relative [&>div:last-child]:z-10"
            : "z-[1]"}>
            {isMobile && sidebarChrome}""", 1
        sig = "export default function Sidebar({ routeReveal }: { routeReveal: SidebarRouteReveal }) {"
        yield sig, sig + """
  return <DivisionProvider><DivisionSidebar routeReveal={routeReveal} /></DivisionProvider>;
}

function DivisionSidebar({ routeReveal }: { routeReveal: SidebarRouteReveal }) {""", 1
        yield "projectScope={\n                <Combobox", "projectScope={\n                <><DivisionPicker /><Combobox", 1
        yield "</Combobox>\n              }\n              onNewProject", "</Combobox></>\n              }\n              onNewProject", 1
        yield "  const projectFolders =", "  const allProjectFolders =", 1
        yield "  const orderedThreads = [", """  const { sections: divisionGroups, toggle: toggleDivision } = useDivisionFolders(allProjectFolders);
  const projectFolders = divisionGroups?.flatMap(section => section.folders) ?? null;
  const orderedThreads = [""", 1
        yield "    projectFolders,\n    toggleProjectFolder:", "    projectFolders, divisionGroups, toggleDivision,\n    toggleProjectFolder:", 1
        yield "    projectFolders,\n    toggleProjectFolder,", "    projectFolders, divisionGroups, toggleDivision,\n    toggleProjectFolder,", 1
        yield "projectFolders !== null && projectFolders.length > 0", "divisionGroups !== null && divisionGroups.length > 0", 1
        yield 'for (const folder of projectFolders) {', """for (const section of divisionGroups ?? []) {
                            if (section.name) items.push(
                              <DivisionHeading key={`division:${section.name}`} name={section.name}
                                count={section.count} expanded={section.folders.length > 0} toggle={toggleDivision} />,
                            );
                            for (const folder of section.folders) {""", 1
        end = "                          }\n                          continue;\n                        }\n                        switch (item.marker)"
        yield end, "                            }\n" + end, 1
        return
    if relative == ROW and not legacy:
        yield 'shouldRecede ? "font-normal" : "font-medium",', 'stripe ? "font-medium text-sidebar-foreground" : shouldRecede ? "font-normal" : "font-medium",', 1
        yield 'isRegeneratingTitle\n          ? "relative truncate text-muted-foreground"\n          : variant !== "slim"', 'isRegeneratingTitle\n          ? "relative truncate text-muted-foreground"\n          : stripe ? "truncate" : variant !== "slim"', 1
        if "status" in flags:
            yield '              {draftIndicator}\n              {title}', """              {stripe && inFolder && !multiline ? (
                <span className="absolute start-3.5 flex items-center" aria-hidden>
                  {topStatus ? (
                    <TopStatusIcon icon={topStatus.icon} className={cn("size-3", topStatus.className, topStatus.icon === "working" && "motion-safe:animate-spin")} />
                  ) : <CircleCheckIcon className="size-3 text-sidebar-muted-foreground" />}
                </span>
              ) : null}
              {draftIndicator}
              {title}""", 1
        yield 'inFolder && "ps-9",', 'inFolder && "ps-9",\n                  stripe && !multiline && "text-sidebar-foreground opacity-100",', 1
    if relative == ROW:
        yield 'import { ProjectFavicon,', 'import { useDivisionStripe, ProjectFavicon,', 1
        line = "  const threadKey = scopedThreadKey(threadRef);"
        args = "thread.environmentId, thread.projectId, thread.id"
        if not legacy:
            args += ', variant === "folder" || variant === "slim"'
        yield line, line + f"\n  const stripe = useDivisionStripe({args});", 1
        yield "data-sidebar-row={threadKey}", "data-sidebar-row={threadKey} style={stripe}", 2
        if "status" in flags:
            for size in ("3", "4"):
                token = '<TopStatusIcon icon={topStatus.icon} className="size-' + size + '" />'
                if size == "3" and not legacy:
                    yield token, ('{stripe && !multiline ? null : topStatus.icon === "working" ? <span aria-hidden className="size-3 shrink-0 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin" /> : ' + token + '}'), 1
                    continue
                yield token, ('{topStatus.icon === "working" ? <span aria-hidden className="size-3 shrink-0 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin" /> : ' + token + '}'), 1
    if relative == BAR:
        yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon, DivisionProvider }', 1
        yield "<SidebarFolderDrop>", "<DivisionProvider><SidebarFolderDrop>", 1
        yield "</SidebarFolderDrop>", "</SidebarFolderDrop></DivisionProvider>", 1
        yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 3
    if relative == FOLDER:
        if not legacy:
            yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon, useDivisionMember }', 1
            yield '  const rowId = sidebarFolderRowId(group.projectKey);', '  const member = useDivisionMember(group.memberProjects);\n  const rowId = sidebarFolderRowId(group.projectKey);', 1
            yield 'data-testid="sidebar-project-folder"', 'data-testid="sidebar-project-folder" style={member ? { marginTop: 0, marginInlineStart: 8 } : undefined}', 1
            yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 1
            return
        yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon }', 1
        yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 1


def transform(relative, data, flags, reverse=False, legacy=False):
    if not flags:
        return data
    text = data.decode()
    options = ",".join(sorted(flags))
    header = "// divisions " + ("v2 " if not legacy else "") + options + "\n"
    if relative == ICON and legacy:
        if not reverse or not text.startswith(header):
            raise ValueError("unexpected legacy patch")
        payload = text[len(header):]
        prefix, separator, tail = payload.partition('import type { EnvironmentProject }')
        marker = 'new Set("' + options + '".split(","))'
        normalized = prefix.replace(marker, 'new Set("OPTIONS".split(","))')
        if not separator or prefix.count(marker) != 1 or hashlib.sha256(normalized.encode()).hexdigest() != (
            "92bc64efaacceef39dce403e30df0741cb86dabac5ef15963296ae8c53eaa050"
        ):
            raise ValueError("modified legacy patch")
        return (separator + tail).encode()
    if relative == ICON:
        for name in ("roles.ts", "provider.tsx"):
            header += Path(__file__).with_name(name).read_text(encoding="utf8").replace("OPTIONS", ",".join(sorted(flags))) + "\n"
    if reverse:
        if not text.startswith(header):
            raise ValueError("unexpected patch version")
        text = text[len(header):]
    for old, new, count in edits(relative, flags, legacy):
        if reverse:
            old, new = new, old
        if text.count(old) != count:
            raise ValueError(f"unexpected source in {relative}")
        text = text.replace(old, new)
    return (text if reverse else header + text).encode()


def change(root, features):
    from contextlib import ExitStack
    if not set(features) <= set(FEATURES):
        raise ValueError("unknown feature")
    with ExitStack() as stack:
        plan = []
        for rel, expected in HASHES.items():
            before = guard(root, rel)
            f = stack.enter_context((root / rel).open("r+b", buffering=0))
            def verify(f=f, rel=rel, before=before):
                current = os.fstat(f.fileno())
                if current.st_nlink != 1 or not os.path.samestat(before, current) or not os.path.samestat(guard(root, rel), current):
                    raise ValueError("target changed")
            verify()
            old = f.read()
            base = old
            if old.startswith(b"// divisions "):
                line = old.splitlines()[0].decode()
                legacy = not line.startswith("// divisions v2 ")
                flags = set(line.split(" ")[-1].split(","))
                if not flags <= set(FEATURES):
                    raise ValueError("unknown patch")
                base = transform(rel, old, flags, True, legacy)
            if hashlib.sha256(base).hexdigest() != expected:
                raise ValueError(f"unsupported source or local changes in {rel}")
            new = transform(rel, base, features)
            if old != new:
                plan.append((f, verify, old, new))
        for f, verify, old, new in plan:
            f.seek(0)
            if f.read() != old:
                raise ValueError("concurrent edit")
            f.seek(0)
            verify()
            if f.write(new) != len(new):
                raise OSError("short write")
            verify()
            f.truncate()
            f.seek(0)
            if f.read() != new:
                raise OSError("readback failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["apply", "restore"])
    parser.add_argument("root", type=Path)
    parser.add_argument("--only", choices=FEATURES, nargs="+")
    args = parser.parse_args()
    change(args.root, set(args.only or FEATURES) if args.action == "apply" else set())
