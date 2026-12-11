#!/usr/bin/env python3
"""Pull upstream skills into this repo, organised by category, with short summaries.

    python3 scripts/sync.py            # re-copy everything at the pinned commits
    python3 scripts/sync.py --update   # move every source to its latest commit first
    python3 scripts/sync.py --index    # only rebuild the README indexes

For each skill in catalog.toml this copies the upstream folder to
skills/<category>/<name>/ and stamps its SKILL.md frontmatter with:
  description:  "<TAG> · <summary>. <original description>"   (Claude Code, T3 chips)
  metadata.short-description: "<TAG> · <summary>"              (Codex, T3 chips)
Nothing else in the skill is changed. skills/custom/ is never touched.

Needs: git, python3 >= 3.11, PyYAML (pip install pyyaml) for reading frontmatter.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("sync.py needs PyYAML:  pip install --user pyyaml   (or: uv run --with pyyaml scripts/sync.py)")

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.toml"
CACHE = ROOT / ".cache"
SKILLS = ROOT / "skills"
MANAGED = SKILLS / ".managed.json"
MAX_DESC = 1024  # Agent Skills spec limit
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---[ \t]*(\r?\n|\Z)", re.S)
TOP_KEY = re.compile(r"^([A-Za-z0-9_-]+)\s*:(.*)$")

INDEX_START, INDEX_END = "<!-- index:start -->", "<!-- index:end -->"


def run(*cmd: str, cwd: Path | None = None) -> str:
    return subprocess.run(cmd, cwd=cwd, check=True, text=True, capture_output=True).stdout.strip()


def load_catalog() -> dict:
    with CATALOG.open("rb") as f:
        return tomllib.load(f)


# ------------------------------------------------------------------ sources
def checkout(key: str, src: dict, update: bool) -> tuple[Path, str]:
    dest = CACHE / key
    if not (dest / ".git").exists():
        CACHE.mkdir(exist_ok=True)
        print(f"  cloning {src['repo']}")
        run("git", "clone", "--quiet", "--filter=blob:none", src["repo"], str(dest))
    if update:
        run("git", "fetch", "--quiet", "origin", cwd=dest)
        ref = run("git", "rev-parse", "origin/HEAD", cwd=dest)
    else:
        ref = src["ref"]
        try:
            run("git", "cat-file", "-e", f"{ref}^{{commit}}", cwd=dest)
        except subprocess.CalledProcessError:
            run("git", "fetch", "--quiet", "origin", cwd=dest)
    run("git", "checkout", "--quiet", "--detach", ref, cwd=dest)
    return dest, ref


def write_new_refs(refs: dict[str, str]) -> None:
    text = CATALOG.read_text()
    for key, ref in refs.items():
        pat = re.compile(rf'(\[sources\.{re.escape(key)}\]\n(?:[^\[]*?\n)?ref\s*=\s*")[0-9a-f]+(")')
        text = pat.sub(rf"\g<1>{ref}\g<2>", text, count=1)
    CATALOG.write_text(text)


# ------------------------------------------------------------------ frontmatter
def q(s: str) -> str:
    """A YAML double-quoted scalar (JSON strings are valid YAML)."""
    return json.dumps(s, ensure_ascii=False)


def stamp(skill_md: Path, name: str, tag: str, summary: str) -> None:
    text = skill_md.read_text(encoding="utf-8")
    m = FM.match(text)
    if not m:
        raise SystemExit(f"{skill_md}: no frontmatter")
    fm_text, body = m.group(1), text[m.end():]
    data = yaml.safe_load(fm_text) or {}
    if data.get("name") != name:
        raise SystemExit(f"{skill_md}: frontmatter name {data.get('name')!r} != catalog name {name!r}")

    short = f"{tag} · {summary}"
    original = " ".join(str(data.get("description", "")).split())
    desc = f"{short}. {original}" if original else short
    if len(desc) > MAX_DESC:
        desc = desc[: MAX_DESC - 1].rstrip() + "…"

    # Split the frontmatter into top-level key blocks so everything we don't touch
    # stays byte-for-byte as upstream wrote it.
    lines = fm_text.splitlines()
    blocks: list[tuple[str | None, list[str]]] = []
    for line in lines:
        km = TOP_KEY.match(line)
        if km and not line.startswith((" ", "\t")):
            blocks.append((km.group(1), [line]))
        elif blocks:
            blocks[-1][1].append(line)
        else:
            blocks.append((None, [line]))

    short_line = f"  short-description: {q(short)}"
    out: list[str] = []
    seen_meta = False
    for key, blines in blocks:
        if key == "description":
            out.append(f"description: {q(desc)}")
        elif key == "metadata":
            seen_meta = True
            head = blines[0].split(":", 1)[1].strip()
            if head and head != "{}":
                raise SystemExit(f"{skill_md}: inline metadata ({head}) not supported, edit by hand")
            kept = [l for l in blines[1:] if not l.strip().startswith("short-description:")]
            out += ["metadata:", short_line] + kept
        else:
            out += blines
    if not seen_meta:
        out += ["metadata:", short_line]

    new_fm = "\n".join(out)
    check = yaml.safe_load(new_fm)
    assert check["name"] == name and check["description"] == desc
    assert check["metadata"]["short-description"] == short
    skill_md.write_text(f"---\n{new_fm}\n---\n{body}", encoding="utf-8")


# ------------------------------------------------------------------ index
def read_desc(skill_md: Path) -> tuple[str, str]:
    m = FM.match(skill_md.read_text(encoding="utf-8"))
    data = yaml.safe_load(m.group(1)) if m else {}
    meta = data.get("metadata") or {}
    short = meta.get("short-description") if isinstance(meta, dict) else None
    return data.get("name", skill_md.parent.name), short or " ".join(str(data.get("description", "")).split())[:110]


def build_indexes(cat: dict) -> None:
    disabled = {s["name"] for s in cat["skill"] if not s.get("enabled", True)}
    origin = {s["name"]: s["source"] for s in cat["skill"]}
    sections = []
    total = on = 0
    for cdir, meta in cat["categories"].items():
        folder = SKILLS / cdir
        folder.mkdir(parents=True, exist_ok=True)
        rows = []
        for md in sorted(folder.glob("*/SKILL.md")):
            name, short = read_desc(md)
            state = "off" if name in disabled else "on"
            total += 1
            on += state == "on"
            src = origin.get(name, "custom")
            rows.append(f"| `${name}` | {short.split(' · ', 1)[-1]} | {src} | {state} |")
        table = "| Skill | What it does | From | Installed |\n|---|---|---|---|\n" + "\n".join(rows) if rows else "_Nothing here yet._"
        (folder / "README.md").write_text(f"# {cdir} ({meta['tag']})\n\n{meta['about']}\n\n{table}\n")
        sections.append(f"### [{cdir}](skills/{cdir}/) · {meta['tag']}\n{meta['about']}\n\n{table}\n")

    readme = ROOT / "README.md"
    body = f"{on} of {total} skills are installed (the rest are `enabled = false` in catalog.toml).\n\n" + "\n".join(sections)
    text = readme.read_text() if readme.exists() else f"{INDEX_START}\n{INDEX_END}\n"
    pre, _, rest = text.partition(INDEX_START)
    _, _, post = rest.partition(INDEX_END)
    readme.write_text(f"{pre}{INDEX_START}\n{body}{INDEX_END}{post}")


# ------------------------------------------------------------------ main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--update", action="store_true", help="move every source to its latest upstream commit")
    ap.add_argument("--index", action="store_true", help="only rebuild README indexes")
    args = ap.parse_args()
    cat = load_catalog()

    if args.index:
        build_indexes(cat)
        print("indexes rebuilt")
        return

    used = {s["source"] for s in cat["skill"]} | {r["source"] for r in cat.get("rule", [])}
    checkouts, new_refs = {}, {}
    for key in sorted(used):
        print(f"source {key}")
        path, ref = checkout(key, cat["sources"][key], args.update)
        checkouts[key] = path
        if ref != cat["sources"][key]["ref"]:
            new_refs[key] = ref

    # remove what the last sync created, so renamed/moved skills don't linger
    old = json.loads(MANAGED.read_text()) if MANAGED.exists() else []
    for rel in old:
        p = ROOT / rel
        if p.is_dir() and not p.is_symlink():
            shutil.rmtree(p)

    managed = []
    for s in cat["skill"]:
        tag = cat["categories"][s["category"]]["tag"]
        src_dir = checkouts[s["source"]] / s["path"]
        if not (src_dir / "SKILL.md").exists():
            raise SystemExit(f"{s['name']}: {src_dir} has no SKILL.md (did upstream move it?)")
        dest = SKILLS / s["category"] / s["name"]
        if dest.exists():
            raise SystemExit(f"{dest} exists and is not managed by sync (custom skill with the same name?)")
        shutil.copytree(src_dir, dest, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
        stamp(dest / "SKILL.md", s["name"], tag, s["summary"])
        managed.append(str(dest.relative_to(ROOT)))

    for r in cat.get("rule", []):
        dest = ROOT / r["dest"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(checkouts[r["source"]] / r["path"], dest)

    MANAGED.write_text(json.dumps(sorted(managed), indent=1) + "\n")
    if new_refs:
        write_new_refs(new_refs)
        print("updated refs:", ", ".join(f"{k}@{v[:7]}" for k, v in new_refs.items()))
    build_indexes(cat)
    print(f"synced {len(managed)} skills. Next: ./install.sh")


if __name__ == "__main__":
    main()
