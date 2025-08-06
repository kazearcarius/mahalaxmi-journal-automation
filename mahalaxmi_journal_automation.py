"""
Mahalaxmi Journal Voucher Automation
-----------------------------------

This script processes a dataset of journal vouchers, verifies that debits
equal credits for each entry and produces summary reports per account.
It demonstrates how automation can reduce manual work in posting over
1,200 vouchers per month for an automotive dealership.

Usage::

    python mahalaxmi_journal_automation.py --input mahalaxmi_vouchers.xlsx --output mahalaxmi_summary.xlsx

Dependencies:
    pandas
"""

import argparse
import pandas as pd


def load_vouchers(path: str) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name='Vouchers')


def check_balances(df: pd.DataFrame) -> pd.DataFrame:
    df['Balanced'] = (df['Debit'].round(2) == df['Credit'].round(2))
    return df


def account_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = df.groupby('Account')['Debit'].sum().reset_index()
    summary.rename(columns={'Debit': 'TotalDebit'}, inplace=True)
    return summary


def export(df: pd.DataFrame, summary: pd.DataFrame, output: str) -> None:
    with pd.ExcelWriter(output) as writer:
        df.to_excel(writer, sheet_name='CheckedVouchers', index=False)
        summary.to_excel(writer, sheet_name='AccountSummary', index=False)
    print(f'Summary written to {output}')


def main() -> None:
    parser = argparse.ArgumentParser(description="Automate Mahalaxmi journal voucher processing")
    parser.add_argument('--input', required=True, help='Path to the vouchers Excel file')
    parser.add_argument('--output', required=True, help='Path to save the summary report')
    args = parser.parse_args()
    df = load_vouchers(args.input)
    df_checked = check_balances(df)
    summary = account_summary(df_checked)
    export(df_checked, summary, args.output)


if __name__ == '__main__':
    main()