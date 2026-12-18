from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# doc du lieu (load relative to this script's folder)
csv_path = Path(__file__).resolve().parent / "customer_data_preprocessing_lab.csv"
df = pd.read_csv(csv_path)

print(df.head())
# print(df.columns.tolist())  # uncomment to check exact column names
# print(df.info())
# print(df.shape)
# print(df.describe())

# print(df.isnull().sum())
# missing_percent = df.isnull().mean() * 100
# print(missing_percent)

# print("Duplicate rows:", df.duplicated().sum())
# print(df[df.duplicated()])

# df = df.drop_duplicates()
# print(df.duplicated().sum())
# print(df.shape)

# print(df[
#     (df["age"] < 0) | (df["age"] > 100)
# ])

print(df[
    df["annual_income_million_vnd"] < 0
])

print(df[
    (df["spending_score"] < 0) |
    (df["spending_score"] > 100)
])


df.loc[
    (df["age"] < 0) | 
    (df["age"] > 100),
    "age"
] = np.nan

df.loc[
     df["annual_income_million_vnd"] < 0,
     "annual_income_million_vnd"
] = np.nan

df.loc[
    (df["spending_score"] < 0) |
    (df["spending_score"] > 100),
    "spending_score"
] = np.nan

sns.boxplot(x=df["annual_income_million_vnd"])
plt.title("annual income _ boxplot")
plt.show()


df["gender"] = (
    df["gender"]
    .replace({
        "Male": "Male",
        "male": "male",
        "M" : "Male",
        "Nam" : "Male",
        "F" : "Female",
        "female" : "Female",
    })
)
df["city"] = df["city"].replate({
    "HCM": "Ho Chi Minh City"
})

df["membership"] = df["membership"].str.title()
print(df["membership"].value_counts(dropna=False))
print(df["gender"].value_counts(dropna=False))
print(df["city"].value_counts(dropna=False))

df_encoded = pd.get_dummies(
    df, colum = [
        "gender",
        "city",
        "menbership"
    ],
    dtype=int
)
print(df_encoded.head())
print(df_encoded.shape)

df_encoded.to_csv("customer_data.csv", index=False)
print("Ghi file thanh cong")
