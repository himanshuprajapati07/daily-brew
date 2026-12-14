# AI notes

Built with Claude. The mistakes below happened in the first build session and can be checked against its log.

## Mistakes and corrections
1. **Weak matches filled the retrieval slots.** Generic words such as "cold brew" let barely related entries into the top 3. Correction: keep only entries scoring at least half of the best match.
2. **Health questions missed the caffeine entry.** The pregnancy and blood-pressure questions did not retrieve it (the blood-pressure one retrieved nothing). Correction: added those words to its keywords.
3. **The documented test command failed.** `unittest discover` reported that `tests/` was not importable. Correction: added `tests/__init__.py`.

4. **Sample facts contradicted the brief.** The first build's sample knowledge base and product FAQ said an opened bottle lasts 24 hours and delivery takes 2 to 4 days, against KB-001 (7 days) and KB-004 (3-7 days). Found when the brief's mandatory facts were applied; the knowledge base was rebuilt and the FAQ changed to 7 days.

## Technical decision
The offer is compared as a `YYYY-MM-DD` date in the offer's own time zone, not the visitor's, so the start and end days are the same for everyone. This was Claude's choice.

**To add yourself:** one decision you made independently, and why. Do not claim the one above unless you can explain and defend it.
