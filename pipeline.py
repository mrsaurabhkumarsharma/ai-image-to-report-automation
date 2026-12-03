"""Image -> structured report demo.

Flow: captured image -> vision model -> JSON fields -> SQLite + Excel-ready CSV -> alert.
The vision call is mocked: it reads a JSON file sitting next to the image name, so
the demo runs offline. Replace `extract_fields` with a real vision API call.
"""
import csv, json, sqlite3, sys
from pathlib import Path

ALERT_THRESHOLD = 50000.0

def extract_fields(image_stem, folder):
    """Mock vision step. Real version: send the image to a vision model, ask for JSON."""
    data = json.loads((Path(folder) / f"{image_stem}.json").read_text())
    data.pop("_note", None)
    return data

def save_sql(rows, db_path):
    con = sqlite3.connect(db_path)
    con.execute("CREATE TABLE IF NOT EXISTS invoices(vendor TEXT, invoice_no TEXT PRIMARY KEY, date TEXT, total REAL)")
    con.executemany("INSERT OR REPLACE INTO invoices VALUES(:vendor,:invoice_no,:date,:total)", rows)
    con.commit()
    return con

def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["vendor", "invoice_no", "date", "total"])
        w.writeheader(); w.writerows(rows)

def send_alert(row):
    # Stub: a real version would send email (smtplib / provider API).
    print(f"ALERT (stub, no email sent): {row['invoice_no']} total {row['total']} exceeds {ALERT_THRESHOLD}")

def run(folder="sample_images", out_dir="out"):
    Path(out_dir).mkdir(exist_ok=True)
    rows = [extract_fields(p.stem, folder) for p in sorted(Path(folder).glob("*.json"))]
    save_csv(rows, Path(out_dir) / "report.csv")
    save_sql(rows, Path(out_dir) / "report.db")
    for r in rows:
        if r["total"] > ALERT_THRESHOLD:
            send_alert(r)
    return rows

if __name__ == "__main__":
    print(len(run()), "records processed")
