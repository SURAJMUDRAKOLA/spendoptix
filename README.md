# SpendOptix Junior PM Take-Home Submission (Suraj)

## Contents
- `cleaned_inventory.csv` — All 16 original rows preserved + `clean_*` columns, `entity_id`, `publisher_group`, `programmatic_status`, `confidence`, `status`, `issue_codes`, and `assumptions`.
- `assumptions_and_issues.csv` — Ranked issue log (`ISS-01` to `ISS-07`) scored by `severity x breadth x likelihood`.
- `assumptions.csv` — Explicit assumptions (`A1` to `A6`), basis, risk if wrong, and how to confirm.
- `verification.csv` — Summary of live verification for 3 properties (`ndtv.in`, `Way2News`, `whatsapp.com`).
- `verification_evidence/` — Raw `ads.txt`, `app-ads.txt`, Play Store metadata, and `sellers.json` extracts.
- `ads_txt_checker.py` — Bonus Python script that crawls `ads.txt` for all verified web domains in `cleaned_inventory.csv` and outputs `ads_txt_report.csv`.
- `SpendOptix_TakeHome_Suraj.pdf` — 2-page executive write-up.

## Running `ads_txt_checker.py`
```bash
pip install requests
python ads_txt_checker.py
```

### Limitations
- Checks web `ads.txt` only; does not automatically resolve Play Store / App Store developer URLs for `app-ads.txt`.
- Counts `DIRECT` vs `RESELLER` lines and checks `google.com` presence, but does not automatically cross-reference `sellers.json` (done separately for the 3 verified rows).
