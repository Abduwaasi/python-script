import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from send_email import sendEmail


report1 = pd.read_excel("../report1_full.xlsx")
report2 = pd.read_excel("../report2_full.xlsx")

# Fill the empty cell in the columns Category and Amount with Unknow and 0 respectively 
report1 = report1.fillna({"Category":"Unknown", "Amount":0})
report2 = report2.fillna({"Category":"Unknown", "Amount":0})

#Convert the date to datetime
report1["Date"] = pd.to_datetime(report1["Date"])
report2["Date"] = pd.to_datetime(report2["Date"])

#Reconcile between the two reports
reconciliation = report1.merge(
    report2,
    on="TransactionID",
    how="outer",
    suffixes=("_Bank","_Erp"),
    indicator= True
)

mismatches = reconciliation[reconciliation["_merge"]!= "both"]
print(mismatches.head())
mismatches.to_excel("reconciliation_result.xlsx", index=False)

pivot = pd.pivot_table(
    report1,
    values="Amount",
    index="Category",
    columns=report1["Date"].dt.month,
    aggfunc="sum",
    fill_value=0
)

print(pivot)

# Save to Excel
pivot.to_excel("summary_report.xlsx")

wb = load_workbook("summary_report.xlsx")
ws = wb.active

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFFFF")
    cell.fill = PatternFill("solid", fgColor="FF0000FF")
    cell.alignment = Alignment(horizontal="center")

for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1):
    cell.font = Font(bold=True)

wb.save("summary_report.xlsx")

sendEmail()