# Contributing

## Changing a check
1. Edit the check in `scripts/check_prep.py`. One check should report one status per item: OK, WARN or FAIL.
2. Update the matching rule in `SKILL.md` and the reference it points to.
3. Run both samples with a fixed date so the news-age check is repeatable.

## Testing
```sh
python -I scripts/check_prep.py scripts/examples/brief.sample.md --today 2026-12-08
python -I scripts/check_prep.py scripts/examples/brief.bad.md --today 2026-12-08
```
The sample should score 96 (one WARN for the older pilot, kept on purpose). The bad brief should fail.

## Adding a section keyword
The checker finds sections by keyword in the heading. If a new heading style is needed, add the keyword to `find(...)` calls in `main()` and to the table at the top of `SKILL.md`.

## Style
Plain words. No em or en dashes. Examples use invented companies and example.com links, never real clients or people.
