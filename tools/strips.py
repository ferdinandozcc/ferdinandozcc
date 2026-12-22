"""The row of three questions in the profile README, one line per repo.

Each repo answers three questions with the names of its own tests and publishes them as strip.json, built by its own
script and checked by its own CI. This copies those files into strips/ (--refresh) and writes the table between the
two markers in README.md from the copies. Nothing in the table is typed by hand, and a question a repo has no test for
reads "not covered yet". CI runs --check, which fails if the table is not what the copies say.

    python tools/strips.py --refresh   # fetch each repo's strip.json from its main branch, then write the table
    python tools/strips.py             # write the table from the copies
    python tools/strips.py --check     # fail if README.md is out of date
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPIES = ROOT / "strips"
OWNER = "ferdinandozcc"
REPOS = [("Agents", "docs/readme/strip.json"), ("pmo-data-foundation", "docs/readme/strip.json"),
         ("contact-deflection-pilot", "docs/readme/strip.json"), ("carf-implementation-desk", "docs/readme/strip.json"),
         ("circuito-adopcion-ia", "leeme/strip.json")]
KEYS = [("touch", "What can it touch?"), ("watch", "Who is watching it?"), ("stop", "How do we stop it?")]
NOT_COVERED = "not covered yet"
START, END = "<!-- strips:start -->", "<!-- strips:end -->"


def refresh() -> None:
    COPIES.mkdir(exist_ok=True)
    for repo, path in REPOS:
        url = f"https://raw.githubusercontent.com/{OWNER}/{repo}/main/{path}"
        with urllib.request.urlopen(url, timeout=30) as reply:  # noqa: S310 (a fixed https address)
            data = json.loads(reply.read().decode("utf-8"))
        (COPIES / f"{repo}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cell(tests: list[dict[str, str]], repo: str, path: str) -> str:
    """The count, linked to the picture in that repo that names each of those tests and its file."""
    if not tests:
        return NOT_COVERED
    n = len(tests)
    picture = path.replace("strip.json", "strip-light.svg")
    return f"[{n} test{'s' if n != 1 else ''}](https://github.com/{OWNER}/{repo}/blob/main/{picture})"


def table() -> str:
    lines = ["| Repo | " + " | ".join(q for _, q in KEYS) + " |", "|---|---|---|---|"]
    for repo, path in REPOS:
        strip = json.loads((COPIES / f"{repo}.json").read_text(encoding="utf-8"))
        found = {q["key"]: q["tests"] for q in strip["questions"]}
        missing = [k for k, _ in KEYS if k not in found]
        if missing:
            raise SystemExit(f"strips/{repo}.json has no answer, not even an empty one, for: {', '.join(missing)}")
        lines.append(f"| [{repo}](https://github.com/{OWNER}/{repo}) | " + " | ".join(cell(found[k], repo, path) for k, _ in KEYS) + " |")
    return "\n".join(lines)


def with_table(readme: str) -> str:
    if START not in readme or END not in readme:
        raise SystemExit(f"README.md needs the two markers {START} and {END}")
    head, rest = readme.split(START, 1)
    return f"{head}{START}\n{table()}\n{END}{rest.split(END, 1)[1]}"


def main() -> int:
    readme = ROOT / "README.md"
    if "--refresh" in sys.argv:
        refresh()
    now = readme.read_text(encoding="utf-8")
    want = with_table(now)
    if "--check" in sys.argv:
        print("the three-question row is up to date" if now == want
              else "the three-question row is out of date: run python tools/strips.py")
        return 0 if now == want else 1
    readme.write_text(want, encoding="utf-8")
    print("wrote the three-question row")
    return 0


if __name__ == "__main__":
    sys.exit(main())
