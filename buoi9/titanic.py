import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("titanic")

# xem thong tin
print(df.head())
df.info()

# thong tin mo ta
print("-thong tin cot so-")
print(df.describe().round(2))


print("-----thong ke cot phan loai-----")
print(df.describe(exclude="number"))

#so sanh mean median cua gia ve
print("------Gia ve-----")
print("Mean", round(df["fare"].mean(), 2))
print("Median", round(df["fare"].mean(), 2))
print("Max", round(df["fare"].mean(), 2))

#kiem tra du lieu
print("---gia tri thieu----")
missing = df.isna().sum()
missing_pct = (missing / len(df) * 100).round(1)
bang_thieu = pd.DataFrame({"so_thieu": missing, "ti_le_%": missing_pct})
print(bang_thieu.sort_values("so_thieu", ascending=False))


#ti le song sot
print("-----Ti le song sot---")
print("tong the: ", round(df["survived"].mean(), 3))
print("--theo gioi tinh---")
print(df.groupby("sex")["survived"].mean().round(3))
print("-----theo hang ve---")
print(df.groupby("pclass")["survived"].mean().round(3))

#bang cheo gioi tinh va hang ve
print("bang cheo: ti le song theo gioi tinh va hang ve: ")
bang_cheo = pd.crosstab(df["sex"], df["pclass"], values=df["survived"], aggfunc ="mean").round(2)
print(bang_cheo)


#truc quan hoa
#phan bo theo tuoi cheo song sot
plt.figure(figsize=(8,4))
sns.histplot(data=df, x="age", hue="alive", bins=20)
plt.title("phan bo hanh khach theo song sot")
plt.xlabel("tuoi")
plt.ylabel("so hanh khach")
plt.show()

#gia ve theo hang ve
plt.figure(figsize=(8, 4))
sns.boxplot(data=df, x="pclass", y="fare")
plt.title("Gia ve theo hang ve")
plt.xlabel("Hang ve")
plt.ylabel("Gia ve")
plt.show()

#so nguoi song/chet theo gioi tinh
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="sex", y="alice")
plt.title("so hnah khach song sot theo gioi tinh")
plt.xlabel("Gioi tinh")
plt.ylabel("so hang khach")
plt.show()



#thong ke mo ta
print("---Thong ke cot so---")
print(df.describe().round(2))


print("---Thong ke cot phan loai---")
print(df.describe(exclude="number"))

#so sanh mean median cua gia ve
print("---Gia ve----")
print("Mean: ", round(df["fare"].mean(), 2))
print("Median: ", round(df["fare"].median(), 2))
print("Max: ", round(df["fare"].max(), 2))

#kiem tra du lieu
print("---Gia tri thieu---")
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(1)
bang_thieu = pd.DataFrame({"so_thieu": missing, "ty_le_%": missing_pct})
bang_thieu = bang_thieu[bang_thieu["so_thieu"] > 0]
print(bang_thieu.sort_values("so_thieu", ascending=False))

#ty le song sot
print("---Ty le song sot---")
print("Tong the: ", round(df["survived"].mean(), 3))
print("----Theo gioi tinh----")
print(df.groupby("sex")["survived"].mean().round(3))
print("----Theo hang ve----")
print(df.groupby("pclass")["survived"].mean().round(3))

#bang cheo gioi tinh va hang ve
print("---Bang cheo: ty le song sot theo gioi tinh va hang ve---")
bang_cheo = pd.crosstab(df["sex"], df["pclass"], values=df["survived"], aggfunc="mean").round(2)
print(bang_cheo)

#truc quan hoa - ve 3 bieu do
#phan bo tuoi theo song sot
# plt.figure(figsize=(8, 4))
# sns.histplot(data=df, x="age", hue="alive", bins=20)
# plt.title("Phan bo hanh khach theo song sot")
# plt.xlabel("Tuoi")
# plt.ylabel("So hanh khach")
# plt.show()

# #gia ve theo hang ve
# plt.figure(figsize=(8, 4))
# sns.boxplot(data=df, x="pclass", y="fare")
# plt.title("Gia ve theo hang ve")
# plt.xlabel("Hang ve")
# plt.ylabel("Gia ve")
# plt.show()

# #So nguoi song/chet theo gioi tinh
# plt.figure(figsize=(6, 4))
# sns.countplot(data=df, x="sex", hue="alive")
# plt.title("So hanh khach song/chet theo gioi tinh")
# plt.xlabel("Gioi tinh")
# plt.ylabel("So hanh khach")
# plt.show()

# corr = df.select_dtypes("number").corr().round(2)
# print("---Ma tran tuong quan---")
# print(corr)

# plt.figure(figsize=(7, 5))
# sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=1, vmax=1)
# plt.title("Ma tran tuong quan giua cac cot so")
# plt.show()

#tim ngoai lai cua gia ve bang quy tac 1.5 IQR
Q1 = df["fare"].quantile(0.25)
Q3 = df["fare"].quantile(0.75)
IQR = Q3 - Q1
nguong_tren = Q3 + 1.5 * IQR

print("---Ngoai lai cua gia ve---")
print("Q1: ", round(Q1, 2))
print("Q3: ", round(Q3, 2))
print("IQR: ", round(IQR, 2))
print("Nguong tren: ", round(nguong_tren, 2))

ngoai_lai = df[df["fare"] > nguong_tren]
print("So hanh khach co gia ve ngoai lai: ", len(ngoai_lai))
print("Ngoai lai thuoc hang ve nao")
print(ngoai_lai["pclass"].value_counts())
print("Ty le song cua nhom ngoai lai: ", round(ngoai_lai["survived"].mean(), 3))

