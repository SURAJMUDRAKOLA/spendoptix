"""
ads_txt_checker.py
------------------
Reads `cleaned_inventory.csv`, extracts unique web domains from `domain_or_bundle`,
fetches `https://<domain>/ads.txt`, parses DIRECT/RESELLER lines, and outputs
`ads_txt_report.csv` with supply-chain summary metrics.
"""

import collections
import csv
import datetime
import time
import requests

HEADERS = {"User-Agent": "SpendOptix-TakeHome-Checker/1.0 (candidate project)"}


def fetch_ads_txt(domain: str):
    """Fetch https://<domain>/ads.txt and return (http_status_or_err, body_text)."""
    try:
        r = requests.get(
            f"https://{domain}/ads.txt",
            headers=HEADERS,
            timeout=10,
            allow_redirects=True,
        )
        return r.status_code, (r.text if r.status_code == 200 else "")
    except requests.RequestException as e:
        return f"ERR:{type(e).__name__}", ""


def parse_ads_txt(text: str):
    """Parse valid ads.txt lines into (ssp_domain, seller_id, relationship)."""
    rows = []
    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 3 and parts[2].upper() in ("DIRECT", "RESELLER"):
            rows.append((parts[0].lower(), parts[1], parts[2].upper()))
    return rows


def main(inp: str = "cleaned_inventory.csv", out: str = "ads_txt_report.csv"):
    with open(inp, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        domains = sorted(
            {
                r["domain_or_bundle"].strip()
                for r in reader
                if r.get("clean_platform") == "Web"
                and "." in r.get("domain_or_bundle", "")
                and "UNVERIFIED" not in r.get("domain_or_bundle", "")
            }
        )

    results = []
    for d in domains:
        status, text = fetch_ads_txt(d)
        recs = parse_ads_txt(text)
        ssps = collections.Counter(r[0] for r in recs).most_common(5)
        direct_cnt = sum(1 for r in recs if r[2] == "DIRECT")
        reseller_cnt = sum(1 for r in recs if r[2] == "RESELLER")
        has_google = "Y" if any(r[0] == "google.com" for r in recs) else "N"
        row = [
            d,
            status,
            "Y" if recs else "N",
            len(recs),
            direct_cnt,
            reseller_cnt,
            "; ".join(f"{s}({c})" for s, c in ssps),
            has_google,
            datetime.datetime.now(datetime.timezone.utc).isoformat(),
        ]
        results.append(row)
        print(f"{d:20s} | status={str(status):>4s} | found={row[2]} | lines={row[3]:>4d} | direct={direct_cnt:>3d} | reseller={reseller_cnt:>4d} | google={has_google}")
        time.sleep(1)

    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "domain",
                "http_status",
                "found",
                "total_lines",
                "direct_count",
                "reseller_count",
                "top_ssps",
                "has_google",
                "checked_at_utc",
            ]
        )
        w.writerows(results)

    found_cnt = sum(1 for r in results if r[2] == "Y")
    print(f"\nSummary: checked {len(results)} web domains; {found_cnt} had valid ads.txt. Saved to {out}.")


if __name__ == "__main__":
    main()
