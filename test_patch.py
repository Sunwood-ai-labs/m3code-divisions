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
    for option in (*mod.FEATURES, "all", "guard"):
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
        flags = set(mod.FEATURES) if option == "all" else {option}
        mod.change(case, flags)
        changed = target.read_bytes()
        assert changed != original
        assert changed.count(b"motion-safe:animate-spin") == (2 if "status" in flags else 0)
        mod.change(case, flags)
        assert changed == target.read_bytes()
        mod.change(case, set())
        assert target.read_bytes() == original
        for rel, digest in mod.HASHES.items():
            assert hashlib.sha256((case / rel).read_bytes()).hexdigest() == digest
        print(option, hashlib.sha256(changed).hexdigest(), "restored")


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(sys.argv[2]))
