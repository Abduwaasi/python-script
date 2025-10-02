from openpyxl import load_workbook

workbook = load_workbook("users.xlsx")
sheet = workbook.active
sheet["A2"] = 2
sheet["B2"] = "Adebayo Abdulwaasi"
sheet["C2"] = "wasiuadekunle73@gmail.com"
workbook.save(filename="users.xlsx")