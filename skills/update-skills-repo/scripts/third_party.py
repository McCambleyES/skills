#!/usr/bin/env python3
"""Update skills installed from other people's repos without losing local edits.

  third_party.py preview <workdir>              back up, fetch, and stage a three-way merge
  third_party.py apply <workdir> <skill> [...]  install the staged result for the named skills

preview changes no installed skill. It writes <workdir>/{base,mine,new,merged}/<skill>/ and state.json.
Edit files under merged/ to resolve conflicts or adjust the result, then apply.
"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path

HOME = Path.home()
SKILLS = HOME / ".claude/skills"
AGENTS = HOME / ".agents"
LOCK = AGENTS / ".skill-lock.json"
SKIP = {"node_modules", ".DS_Store", "__pycache__"}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True)


def read_dir(d):
    """{relative path: (bytes, executable)}"""
    if not d.exists():
        return {}
    return {str(p.relative_to(d)): (p.read_bytes(), os.access(p, os.X_OK))
            for p in d.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(d).parts)}


def read_tree(repo, tree):
    out = {}
    for line in git(repo, "ls-tree", "-r", "-z", tree).stdout.decode().split("\0"):
        if line:
            meta, name = line.split("\t", 1)
            mode, _, sha = meta.split()
            out[name] = (git(repo, "cat-file", "blob", sha).stdout, mode == "100755")
    return out


def write_dir(d, files):
    """Make d hold exactly these files, leaving SKIP entries alone."""
    for name in set(read_dir(d)) - set(files):
        (d / name).unlink()
    for name, (data, exe) in files.items():
        p = d / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        p.chmod(0o755 if exe else 0o644)


def content(files):
    return {k: v[0] for k, v in files.items()}


def backup():
    dest = HOME / ".claude/backups" / time.strftime("third-party-skills-%Y-%m-%d-%H%M%S")
    dest.mkdir(parents=True)
    shutil.copy2(LOCK, dest / "skill-lock.json")
    for name in json.loads(LOCK.read_text())["skills"]:
        live = SKILLS / name
        if live.exists():
            write_dir(dest / name, read_dir(live.resolve()))
            if read_dir(dest / name) != read_dir(live.resolve()) and content(read_dir(dest / name)) != content(read_dir(live.resolve())):
                sys.exit(f"backup of {name} doesn't match; stopping")
    return dest


def preview(work):
    if work.exists() and any(work.iterdir()):
        sys.exit(f"{work} isn't empty; use a new folder")
    work.mkdir(parents=True, exist_ok=True)
    saved = backup()
    lock = json.loads(LOCK.read_text())["skills"]
    repos, state = {}, {"backup": str(saved), "skills": {}}
    for url in sorted({v["sourceUrl"] for v in lock.values()}):
        repos[url] = work / "repos" / str(len(repos))
        subprocess.run(["git", "clone", "-q", url, str(repos[url])], check=True)
    for name, entry in sorted(lock.items()):
        repo, path = repos[entry["sourceUrl"]], os.path.dirname(entry["skillPath"])
        old = entry["skillFolderHash"]
        head = git(repo, "rev-parse", "HEAD:" + path)
        info = {"old": old, "status": "ok", "conflicts": []}
        state["skills"][name] = info
        if not (SKILLS / name).exists():
            info["status"] = "not installed"
        elif head.returncode:
            info["status"] = "moved or removed upstream"
        elif git(repo, "cat-file", "-t", old).returncode:
            info["status"] = "installed version not found upstream, merge by hand"
        if info["status"] != "ok":
            print(f"SKIP      {name}: {info['status']}")
            continue
        info["new"] = head.stdout.decode().strip()
        base, new = read_tree(repo, old), read_tree(repo, info["new"])
        mine = read_dir((SKILLS / name).resolve())
        info["edited"] = sorted(f for f in {*base, *mine} if base.get(f, [0])[0] != mine.get(f, [0])[0])
        for label, files in (("base", base), ("mine", mine), ("new", new)):
            write_dir(work / label / name, files)
        merged = {}
        for f in sorted({*base, *mine, *new}):
            b, m, n = (d.get(f, (None, False)) for d in (base, mine, new))
            if m[0] == b[0]:
                result = n
            elif n[0] in (b[0], m[0]):
                result = m
            elif None in (b[0], m[0], n[0]):
                result = m if m[0] is not None else n
                info["conflicts"].append(f + " (deleted on one side)")
            else:
                run = subprocess.run(["git", "merge-file", "-p", "--diff3", "-L", "mine", "-L", "installed version",
                                      "-L", "upstream", *(str(work / d / name / f) for d in ("mine", "base", "new"))],
                                     capture_output=True)
                result = (run.stdout or m[0], n[1])
                if run.returncode:
                    info["conflicts"].append(f)
            if result[0] is not None:
                merged[f] = result
        write_dir(work / "merged" / name, merged)
        label = ("same" if info["new"] == old else "CONFLICT" if info["conflicts"] else
                 "merge" if info["edited"] else "update")
        if label != "same" or info["edited"]:
            print(f"{label:9} {name}  your edits: {', '.join(info['edited']) or 'none'}"
                  + (f"  conflicts: {', '.join(info['conflicts'])}" if info["conflicts"] else ""))
    (work / "state.json").write_text(json.dumps(state, indent=1))
    print(f"\nbackup: {saved}\nstaged: {work}/merged")


def apply(work, names):
    state = json.loads((work / "state.json").read_text())
    before = json.loads(LOCK.read_text())["skills"]
    for n in names:
        info = state["skills"].get(n)
        if not info or info["status"] != "ok":
            sys.exit(f"{n}: not staged")
        if info["new"] == info["old"]:
            sys.exit(f"{n}: no upstream change")
        if content(read_dir((SKILLS / n).resolve())) != content(read_dir(work / "mine" / n)):
            sys.exit(f"{n}: changed since the preview; run preview again")
        if any(b"<<<<<<< mine" in v[0] for v in read_dir(work / "merged" / n).values()):
            sys.exit(f"{n}: conflict markers left in merged/")
    run = subprocess.run(["npx", "-y", "skills", "update", *names, "-g", "-y"], stdin=subprocess.DEVNULL,
                         capture_output=True, text=True)
    failed = []
    for n in names:
        live = (SKILLS / n).resolve()
        entry = json.loads(LOCK.read_text())["skills"].get(n, {})
        if entry.get("skillFolderHash") == state["skills"][n]["new"] and \
                content(read_dir(live)) == content(read_dir(work / "new" / n)):
            write_dir(live, read_dir(work / "merged" / n))
            print(f"installed {n}")
        else:  # upstream moved on since the preview, or the updater failed
            write_dir(live, read_dir(work / "mine" / n))
            lock = json.loads(LOCK.read_text())
            lock["skills"][n] = before[n]
            LOCK.write_text(json.dumps(lock, indent=2))
            failed.append(n)
            print(f"RESTORED  {n}: the updater's result doesn't match the preview")
    if failed:
        sys.exit("Run preview again for: " + ", ".join(failed) + "\n" + run.stdout[-1500:] + run.stderr[-1500:])


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "preview":
        preview(Path(sys.argv[2]).expanduser().resolve())
    elif len(sys.argv) > 3 and sys.argv[1] == "apply":
        apply(Path(sys.argv[2]).expanduser().resolve(), sys.argv[3:])
    else:
        sys.exit(__doc__)
