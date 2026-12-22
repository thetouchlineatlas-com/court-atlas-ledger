# The Court Atlas forecast ledger

This repository records The Court Atlas basketball forecasts and their later results. The website is at https://thecourtatlas.com. Forecasts are estimates, not guarantees.

- `ledger.json` contains statistical forecasts, hashes, grading and appended dispositions.
- `ledger.csv` provides a tabular view of the same statistical records.
- `records/<record-id>.json` contains the original statistical forecast in canonical JSON.
- `ai.json` contains a separate NBA AI panel and its derived scores. Historical pilot records are excluded. Since 22 December 2026 it holds a summary of each record: the long list of source references (`evidence.sources`) is left out to keep the file small. Each `sha256` in it refers to the complete original in `ai-records/`.
- `ai-records/<record-id>.json` contains each complete original live AI forecast, including its source references. These records do not change the statistical forecast.
- `SHA256SUMS` lists checksums of exported data files. Run `python3 verify.py` to check files and forecast hashes without installing dependencies.

Canonical JSON uses UTF-8, sorted object keys, no whitespace between tokens, and unescaped Unicode. SHA-256 covers those original bytes. Grading and corrections are appended separately; original forecasts are not rewritten. Early (T−24h) and NBA final (T−60m) are separate horizons. Missed deadlines do not produce retrospective forecasts.

To check a hash, run `sha256sum` on the file in `records/` (or in `ai-records/`) exactly as stored, or run `python3 verify.py`. Do not rebuild a record from `ledger.json` or `ai.json` and hash that: `ai.json` holds summaries, and many JSON libraries rewrite numbers (for example `1.0` becomes `1`), which changes the bytes and the hash even though the forecast is the same.

A hash proves that bytes match a recorded digest. It does not independently prove when a prediction became public; repository commit history is separate publication evidence. Match cancellations, time changes and result corrections remain visible in the exported record.

When a game moves after the lock: a new tip-off time on the same local game day keeps the forecast, provided it locked before both the old and the new time, and it is graded; these moves are listed in `tipoff_changes` in `ledger.json`. A move to another day, a postponement or a cancellation voids it (`dispositions`). A forecast voided before this rule existed can be restored: `corrections` then holds both the original `void_schedule_change` entry and a `lock_reinstated` entry, and the forecast record and its hash do not change.

Public forecast data is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Attribution: **The Court Atlas**, with a link to this repository or the website. Raw source feeds, credentials, private operational data and messages are not included or licensed by this repository. The verification script is provided under the MIT license stated in its header.
