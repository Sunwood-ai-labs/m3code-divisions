from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import stat
import sys
import hashlib
import os

import patch as mod


def check_dir(d):
    for part in reversed([d, *d.parents]):
        s = part.lstat()
        if not stat.S_ISDIR(s.st_mode) or getattr(s, "st_file_attributes", 0) & 1024:
            raise ValueError("unsafe parent")


def fresh(parent, name):
    check_dir(parent)
    child = parent / name
    child.mkdir()
    check_dir(child)
    return child


def rejected(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("unsafe input accepted")


def run(source, parent):
    mod.guard(source)
    original = (source / mod.ROW).read_bytes()
    assert hashlib.sha256(original).hexdigest() == mod.BASE
    if not parent.is_absolute() or ".." in parent.parts:
        raise ValueError("expected absolute test directory")
    tests = fresh(parent, "division-tests")
    migration = ("upgrade", "legacy-restore", "tamper") if len(sys.argv) > 3 else ()
    for option in (*mod.FEATURES, "all", "guard", *migration):
        case = fresh(tests, option)
        for rel in mod.HASHES:
            folder = case
            for part in rel.parent.parts:
                if not (folder / part).exists():
                    fresh(folder, part)
                folder = folder / part
                check_dir(folder)
            mod.guard(source, rel)
            data = (source / rel).read_bytes()
            with (case / rel).open("xb", buffering=0) as f:
                if not os.path.samestat(mod.guard(case, rel), os.fstat(f.fileno())):
                    raise ValueError("target changed")
                if f.write(data) != len(data):
                    raise OSError("short write")
        target = case / mod.ROW
        folder = target.parent
        if option == "guard":
            rejected(lambda: mod.change(case / ".." / option, {"blue"}))
            rejected(lambda: mod.change(Path("."), {"blue"}))
            real = Path.lstat
            for bad, links, attr in [(target, 2, 0), (target, 1, 1024), (folder, 1, 1024), (parent, 1, 1024)]:
                def altered(p):
                    if p == bad:
                        return SimpleNamespace(st_mode=real(p).st_mode, st_nlink=links, st_file_attributes=attr)
                    return real(p)
                with patch.object(Path, "lstat", altered):
                    rejected(lambda: mod.change(case, {"blue"}))
            assert target.read_bytes() == original
            print("guard: traversal, relative root, simulated links rejected")
            continue
        if option in ("upgrade", "legacy-restore", "tamper"):
            previous = Path(sys.argv[3])
            import subprocess
            subprocess.run([sys.executable, "-I", "-B", str(previous / "patch.py"),
                            "apply", str(case), "--only", "blue", "ledger"], check=True, timeout=15)
            if option == "tamper":
                icon = case / mod.ICON
                data = icon.read_bytes().replace(b"Open local roles", b"Modified roles")
                icon.write_bytes(data)
                snapshot = {rel: (case / rel).read_bytes() for rel in mod.HASHES}
                rejected(lambda: mod.change(case, set(mod.FEATURES)))
                assert snapshot == {rel: (case / rel).read_bytes() for rel in mod.HASHES}
                print("modified legacy patch rejected, all files unchanged")
                continue
            if option == "legacy-restore":
                mod.change(case, set())
                for rel in mod.HASHES:
                    assert (case / rel).read_bytes() == (source / rel).read_bytes()
                print("legacy patch restored")
                continue
        flags = set(mod.FEATURES) if option in ("all", "upgrade") else {option}
        mod.change(case, flags)
        changed = target.read_bytes()
        assert changed != original
        assert changed.count(b"motion-safe:animate-spin") == (3 if "status" in flags else 0)
        bar = (case / mod.BAR).read_text(encoding="utf8")
        assert bar.count("<SidebarChromeHeader ") == 1
        assert bar.count("{!isMobile && sidebarChrome}") == 1
        assert bar.count("{isMobile && sidebarChrome}") == 1
        assert "<SidebarTrigger" not in bar
        assert bar.count("<SidebarThreadHeader") == bar.count("<DivisionPicker") == 1
        for handler in ("onNewProject", "onNewThread", "onSearchKeyDown", "onClearSearch"):
            assert bar.count(handler + "=") == (source / mod.BAR).read_text(encoding="utf8").count(handler + "=") > 0
        snapshot = {rel: (case / rel).read_bytes() for rel in mod.HASHES}
        mod.change(case, flags)
        assert snapshot == {rel: (case / rel).read_bytes() for rel in mod.HASHES}
        if option == "upgrade":
            mod.change(case, {"purple"})
            assert b"useDivisionStripe" in target.read_bytes()
            mod.change(case, flags)
            assert snapshot == {rel: (case / rel).read_bytes() for rel in mod.HASHES}
        mod.change(case, set())
        assert target.read_bytes() == original
        for rel, digest in mod.HASHES.items():
            assert hashlib.sha256((case / rel).read_bytes()).hexdigest() == digest
        print(option, hashlib.sha256(changed).hexdigest(), "restored")


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(sys.argv[2]))
