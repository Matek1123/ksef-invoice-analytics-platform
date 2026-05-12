import os
import pandas as pd
from lxml import etree

INVOICE_DIR = "data/invoices"
OUTPUT_PATH = "data/processed/invoices.csv"

records = []

for file_name in os.listdir(INVOICE_DIR):
    if not file_name.endswith(".xml"):
        continue

    file_path = os.path.join(INVOICE_DIR, file_name)
    tree = etree.parse(file_path)
    root = tree.getroot()

    record = {
        "invoice_number": root.findtext("InvoiceNumber"),
        "issue_date": root.findtext("IssueDate"),
        "seller_name": root.findtext("Seller/Name"),
        "seller_nip": root.findtext("Seller/NIP"),
        "buyer_name": root.findtext("Buyer/Name"),
        "buyer_nip": root.findtext("Buyer/NIP"),
        "net_amount": float(root.findtext("NetAmount")),
        "vat_amount": float(root.findtext("VatAmount")),
        "gross_amount": float(root.findtext("GrossAmount")),
        "currency": root.findtext("Currency"),
        "source_file": file_name
    }

    records.append(record)

df = pd.DataFrame(records)
df.to_csv(OUTPUT_PATH, index=False)

print("Parsed invoices:", len(df))
print(df.head())
