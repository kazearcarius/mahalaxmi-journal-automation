# Mahalaxmi Journal Voucher & Cash Flow Automation

This project showcases the automation built for Mahalaxmi Motors (a Tata Motors dealership) to process thousands of journal vouchers and improve cash‑flow visibility. It demonstrates how repetitive accounting tasks can be streamlined using Python and Excel.

## Scenario

The finance team at Mahalaxmi Motors posted over 1,200 journal vouchers each month. Ensuring that every debit entry matched a corresponding credit entry was labour‑intensive. Additionally, management needed dashboards to track receivables and expense allocations.

## Key Features

* **Voucher ingestion** – Load a CSV/Excel file containing voucher dates, numbers, accounts and debit/credit amounts.
* **Balance verification** – Automatically check that each voucher entry is balanced (debit equals credit).
* **Account summaries** – Aggregate total debits per account to support cash‑flow analysis.
* **Excel reporting** – Export checked vouchers and account summaries into a neatly formatted workbook with coloured headers.

## Files

* `mahalaxmi_vouchers.xlsx` – A mock dataset of journal vouchers for 2023–2024 with colour‑coded headers and a summary tab.
* `mahalaxmi_journal_automation.py` – Script that reads the vouchers, validates balances and generates a summary.

## Usage

Generate the summary report with:

```bash
python mahalaxmi_journal_automation.py --input mahalaxmi_vouchers.xlsx --output mahalaxmi_summary.xlsx
```

The generated `mahalaxmi_summary.xlsx` will contain a `CheckedVouchers` sheet with a `Balanced` column and an `AccountSummary` sheet listing total debits per account.