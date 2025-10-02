import pandas as pd
data = {
    "name":["Abdulwaasi", "Abibat", "Muhammad"],
    "age":[29, 25, 1]
}
df = pd.DataFrame(data)
print(df.head())