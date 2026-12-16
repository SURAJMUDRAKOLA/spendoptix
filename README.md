# SpendOptix Junior PM Take-Home (Suraj)

Making multi-platform ad inventory data trustworthy for a media planner.
Submitted 15 Dec 2026. The write-up is in `SpendOptix_TakeHome_Suraj.pdf` (2 pages).

## Where to find each deliverable

| Brief task | Files |
|---|---|
| **1. Find the problems** (top 5 issues, cleaned file, assumptions) | `cleaned_inventory.csv`, `assumptions_and_issues.csv`, `assumptions.csv` |
| **2. Verify three rows** (ndtv.in, Way2News, whatsapp.com) | `verification.csv`, `verification_evidence/` |
| **3. Think like a PM** (Hindi news, mobile, UP, women 25-34, floor under Rs 100) | Section 4 of the PDF |
| **Bonus** (script) | `ads_txt_checker.py`, `ads_txt_report.csv` |
| **Write-up** (2 pages max) | `SpendOptix_TakeHome_Suraj.pdf` |

## Files

- `cleaned_inventory.csv`: all 16 original rows, with original values untouched. Added columns: `entity_id`, `publisher_group`, `domain_or_bundle`, `clean_platform`, `clean_environment`, `clean_language`, `secondary_languages`, `category`, `programmatic_status`, `reach_note`, `floor_note`, `confidence`, `status`, `issue_codes`, `assumptions`.
- `assumptions_and_issues.csv`: the ranked issue log (`ISS-01` to `ISS-07`), scored by severity x breadth x likelihood.
- `assumptions.csv`: assumptions `A1` to `A6`, with basis, risk if wrong, and how to confirm.
- `verification.csv`: results of the three verified properties.
- `verification_evidence/`: raw `ads.txt`, `app-ads.txt`, Play Store text and `sellers.json` extracts, plus `manual_check_notes.txt` (my own browser checks).
- `ads_txt_checker.py` and `ads_txt_report.csv`: the bonus script and its output.

## How I approached it

1. **Tested every row on 8 checks (B1 to B8):** buyability, language, duplicate entities, label integrity, schema hygiene, reach plausibility, floor consistency and missing fields.
2. **Ranked issues** by severity x breadth x likelihood, and labelled each finding **CONFIRMED** (seen in the data or a public source), **LIKELY** (strong inference) or **UNVERIFIED**.
3. **Cleaned without deleting.** No row was removed and no original value was changed. Corrections go into new columns, each with a reason. `reach_m` and `floor_cpm_inr` are left as given, because there is no source to correct them with.
4. **Verified three rows** against public ads.txt, app-ads.txt, sellers.json and the Play Store, then rechecked the key sources by hand.

### `status` values in `cleaned_inventory.csv`

| Value | Meaning |
|---|---|
| `FLAG` | Keep the row, but a planner should treat it with caution (the reason is in the notes columns) |
| `REMOVE_FROM_BUYABLE_LIST` | Likely not available as a DV360 deal; the row stays in the file |

## Running `ads_txt_checker.py`

```bash
pip install requests
python ads_txt_checker.py
```

It reads the web domains in `cleaned_inventory.csv`, fetches each `ads.txt`, and writes `ads_txt_report.csv`: HTTP status, found or not, line counts, DIRECT vs RESELLER counts, top SSPs and whether `google.com` appears. In my run, 5 of 7 domains returned a valid file.

### Limitations

- A missing `ads.txt` (404 or 0 lines) means no public file was found. It does not prove that programmatic buying is impossible.
- A valid `ads.txt` shows who is authorised to sell. It does not show that a specific SpendOptix deal is active in DV360, or that reach and floor are accurate.
- It checks web `ads.txt` only. It does not find `app-ads.txt` from app store developer links.
- It does not cross-reference `sellers.json`. That was done by hand for sampled seller IDs on the three verified rows.

## AI use

I used an AI assistant (Claude) to help structure the audit, draft the CSV schema and the script, and format the write-up. The `ads.txt`, `app-ads.txt`, `sellers.json` and Play Store data were first fetched by script. I then re-checked the key sources in a browser (see `verification_evidence/manual_check_notes.txt`). The ranking, assumptions and PM answer are my own decisions.