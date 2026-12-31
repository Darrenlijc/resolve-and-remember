---
name: resolve-and-remember
description: Turn review comments into lasting rules. Use when the user comments on, corrects, deletes or rejects part of a draft (document, slides, page, code), when the same correction comes up again, before handing over any draft for review, or when they say "以后都这样", "记住", "always do this", "stop doing this", or ask which corrections they repeat most.
---

# Resolve and remember / 解决并记住

Office software resolves a comment and hides it. That was fine when a colleague was on the other side, because the colleague remembered. You don't, unless you write it down.

Reply in the user's language. All commands: `python3 scripts/rules.py --help`. Rules live in `.remember/` in the project folder; use `--home` for rules that should follow the user everywhere.

## 1. Before you write or hand over a draft

1. Run `rules.py list`. Add `--for "<reader>"` when the draft goes to a named person.
2. Follow every active rule that fits this kind of draft.
3. Check the finished draft against each rule. Fix what you can prove is wrong. For each rule you applied, run `rules.py used <id>`.
4. Report only what needs a decision, in one short list. If nothing does, say so in one line.

## 2. While the user is correcting you

For each comment you act on, log three things: what was there, what they said, what it became.

    rules.py log --before "Source: internal analysis" --comment "删除" --after "" --where "report.html footer"

A bare "delete" teaches nothing on its own, so always fill in `--before`.

The command prints earlier comments that look alike. It matches wording only. Read them yourself and decide whether they mean the same thing.

## 3. The second time they say it

Once is an opinion. Twice is a rule. When a correction repeats an earlier one, make the fix first, then ask one question with three answers:

- 就改这里 / just here
- 这份都改 / everywhere in this draft
- 以后都这样 / always

On "always", save it in the user's own words, plus how to check it:

    rules.py add --rule "Don't add small-print source notes in footers" --quote "删除" --scope "slides" --from "DL" --check "no text under 12px in the footer"

Never save a rule they did not confirm. Never guess silently: ask, or fix only the one place. If they already said "always" or "以后都这样", save it without asking.

## 4. Sweep

After saving a rule, offer to check other open drafts. Show the list of places first, and change them after the user agrees.

## 5. Keep the list short

- A rule not used for 60 days expires on its own. `rules.py list --all` still shows it; `rules.py revive <id>` brings it back.
- If a new rule contradicts an old one, show both and ask which wins.
- Taste ("ugly") rarely makes a good rule. Log which option they picked and which they rejected instead.
- Don't log passwords, client names or personal details. Replace them with a placeholder.

## 6. When they ask how it's going

`rules.py report` shows the most repeated comments and how many were said more than once. The one number that matters is how often the user had to say the same thing twice. Treat each one as a bug.
