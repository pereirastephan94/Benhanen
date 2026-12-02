# Job search refresh

Scripts behind the daily job refresh for the tracker sheet. Not part of the portfolio site.

- `fh.py`: pulls postings from freehire.me's public API (free for personal, non-commercial use; it republishes LinkedIn and ATS listings with posting dates). `india` mode searches Mumbai, Bengaluru, Pune, Navi Mumbai and Thane; `remote` mode searches remote roles.
- `score.py`, `remote_score.py`: filter by target titles, experience (3 to 10 years) and, for remote, whether the role is open worldwide, to India, or to APAC.
- `merge_keys.py`: the company and title keys used to drop duplicates.
- `daily.py WORKDIR [DAYS]`: runs all of the above for the last DAYS days (default 3), drops anything already tracked, and writes `new_jobs.csv` and `new_links.csv` with Job IDs that continue the sheet's numbering.
- `state_seed.json`: the tracked-jobs state as of the first load (next ID J180). Copy it to `WORKDIR/state.json` only if the working copy is lost.
