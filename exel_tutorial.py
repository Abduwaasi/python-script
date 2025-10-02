from openpyxl import Workbook, load_workbook
import json
workbook = load_workbook("reviews-sample.xlsx")
print(workbook.worksheets)
sheet =  workbook.active
# print(sheet)

# print(sheet.title)
# row1 = f"{sheet['A2'].value} {sheet['B2'].value} {sheet['C2'].value}"
# print(row1)

# workbook = Workbook()
# sheet = workbook.active

# sheet["A1"] ="Serial Number"
# sheet["B1"] ="FUll Name"
# sheet["C1"] ="Email Address"

# workbook.save(filename="users.xlsx")
# data = sheet["A:O"]
# print(len(data))
# for cell in data:
#     print(cell)

products = {}
for row in sheet.iter_rows(min_row=2, max_row=5, min_col=4, max_col=7, values_only=True):
    product_id = row[0]
    product={
        'product_parent': row[1],
        'product_title': row[2], 
        'product_category': row[3],
    }
    products[product_id]= product

print(json.dumps(products))