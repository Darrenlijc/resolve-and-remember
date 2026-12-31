#!/usr/bin/env python3
"""Store review comments and the rules that come out of them. Standard library only, no network."""
import argparse, json, sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

DAYS = 60


def load(p):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []


def save(p, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    tmp.replace(p)


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def alike(a, b):
    """0 to 1, overlap of two-character pieces. Works for Chinese and English."""
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    A, B = ({s[i:i + 2] for i in range(len(s) - 1)} or {s} for s in (a, b))
    return len(A & B) / len(A | B)


def active(r, today):
    return date.fromisoformat(r["last_used"]) + timedelta(days=DAYS) >= today


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--home", action="store_true", help="use ~/.remember instead of ./.remember")
    ap.add_argument("--dir", help="use this folder")
    ap.add_argument("--today", help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("log", help="log one comment")
    for k in ("before", "comment"):
        s.add_argument("--" + k, required=True)
    s.add_argument("--after", default="")
    s.add_argument("--where", default="")
    s = sub.add_parser("add", help="save a confirmed rule")
    s.add_argument("--rule", required=True)
    s.add_argument("--quote", default="", help="the user's own words")
    s.add_argument("--scope", default="all")
    s.add_argument("--from", dest="who", default="")
    s.add_argument("--check", default="")
    s = sub.add_parser("list", help="show active rules")
    s.add_argument("--all", action="store_true", help="include expired rules")
    s.add_argument("--for", dest="who", help="only rules from this person")
    for k in ("used", "revive", "remove"):
        s = sub.add_parser(k)
        s.add_argument("id", type=int)
    sub.add_parser("report", help="what gets repeated most")
    a = ap.parse_args(argv)
    root = Path(a.dir) if a.dir else (Path.home() if a.home else Path.cwd()) / ".remember"
    C, R = root / "comments.jsonl", root / "rules.jsonl"
    today = date.fromisoformat(a.today) if a.today else date.today()

    if a.cmd == "log":
        rows = load(C)
        def score(r):
            c = alike(a.comment, r["comment"])
            b = alike(a.before, r["before"])
            return b if c == 1 and len(norm(a.comment)) <= 6 else max(c, (b + c) / 2)
        near = sorted(((score(r), r) for r in rows), key=lambda x: -x[0])[:3]
        near = [x for x in near if x[0] >= .35]
        rows.append(dict(date=str(today), before=a.before, comment=a.comment, after=a.after, where=a.where))
        save(C, rows)
        print(f"logged #{len(rows)}")
        for sc, r in near:
            print(f"looks like {r['date']} ({sc:.0%}): \"{r['comment']}\" on \"{r['before'][:80]}\"")
        return 0
    if a.cmd == "report":
        rows = load(C)
        n = Counter(r["comment"].strip() for r in rows)
        print(f"{len(rows)} comments, {sum(v - 1 for v in n.values())} repeated word for word")
        for w, v in n.most_common(3):
            print(f"{v}|{w}")
        return 0

    rows = load(R)
    if a.cmd == "add":
        i = max((r["id"] for r in rows), default=0) + 1
        rows.append(dict(id=i, rule=a.rule, quote=a.quote, scope=a.scope, who=a.who, check=a.check,
                         created=str(today), last_used=str(today), uses=0))
        save(R, rows)
        print(f"saved rule {i}")
        return 0
    if a.cmd == "list":
        shown = [r for r in rows if (a.all or active(r, today)) and (not a.who or r["who"] in ("", a.who))]
        for r in shown:
            tail = "" if active(r, today) else "  [expired]"
            print(f"{r['id']}. {r['rule']}  (scope: {r['scope']}; said by {r['who'] or 'user'} on {r['created']}: \"{r['quote']}\"; used {r['uses']}x){tail}")
            if r["check"]:
                print(f"   check: {r['check']}")
        if not shown:
            print("no rules")
        return 0
    hit = next((r for r in rows if r["id"] == a.id), None)
    if not hit:
        print(f"no rule {a.id}", file=sys.stderr)
        return 1
    if a.cmd == "remove":
        rows.remove(hit)
    else:
        hit["last_used"] = str(today)
        hit["uses"] += a.cmd == "used"
    save(R, rows)
    print(f"{a.cmd} {a.id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
