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


def edits(relative, flags):
    if relative == ROW:
        yield 'import { ProjectFavicon,', 'import { useDivisionStripe, ProjectFavicon,', 1
        line = "  const threadKey = scopedThreadKey(threadRef);"
        yield line, line + "\n  const stripe = useDivisionStripe(thread.environmentId, thread.projectId, thread.id);", 1
        yield "data-sidebar-row={threadKey}", "data-sidebar-row={threadKey} style={stripe}", 2
        if "status" in flags:
            for size in ("3", "4"):
                token = '<TopStatusIcon icon={topStatus.icon} className="size-' + size + '" />'
                yield token, ('{topStatus.icon === "working" ? <span aria-hidden className="size-3 shrink-0 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin" /> : ' + token + '}'), 1
    if relative == BAR:
        yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon, DivisionProvider }', 1
        yield "<SidebarFolderDrop>", "<DivisionProvider><SidebarFolderDrop>", 1
        yield "</SidebarFolderDrop>", "</SidebarFolderDrop></DivisionProvider>", 1
        yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 3
    if relative == FOLDER:
        yield 'import { ProjectFavicon }', 'import { DivisionWorkspaceIcon }', 1
        yield "<ProjectFavicon project=", "<DivisionWorkspaceIcon group=", 1


def transform(relative, data, flags, reverse=False):
    if not flags:
        return data
    text = data.decode()
    header = "// divisions " + ",".join(sorted(flags)) + "\n"
    if relative == ICON:
        for name in ("roles.ts", "provider.tsx"):
            header += Path(__file__).with_name(name).read_text(encoding="utf8").replace("OPTIONS", ",".join(sorted(flags))) + "\n"
    if reverse:
        if not text.startswith(header):
            raise ValueError("unexpected patch version")
        text = text[len(header):]
    for old, new, count in edits(relative, flags):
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
                flags = set(old.splitlines()[0].decode().split(" ")[2].split(","))
                if not flags <= set(FEATURES):
                    raise ValueError("unknown patch")
                base = transform(rel, old, flags, True)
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
