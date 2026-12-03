# AI Image-to-Report Automation

Turns captured images (invoices, forms, site photos) into structured records with vision AI, stores them in SQL and a spreadsheet-ready CSV, and raises alerts.

> **Demo project.** The "images" are sample JSON files that stand in for a vision model's output, with made-up vendors and amounts. No real vision API or email is called. It is a small demo of the pipeline, not production code.

## Pipeline

```
image -> vision model -> JSON fields -> SQLite + CSV (opens in Excel) -> alert if total > threshold
```

## Run

```
python pipeline.py
python -m unittest discover -s tests
```
Output goes to `out/report.csv` and `out/report.db`.

## Going to production
- Replace `extract_fields` with a call to a vision model that returns JSON.
- Replace `send_alert` with an email provider call.
- Write `.xlsx` with `openpyxl` if you need native Excel.
