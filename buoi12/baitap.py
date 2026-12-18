# Lab 2 - Tiền xử lý dữ liệu khách hàng
# Đặt file CSV cùng thư mục rồi chạy: python lab2_customer_preprocessing.py
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)   # in đủ cột

# ===== A. KHÁM PHÁ DỮ LIỆU =====
df = pd.read_csv("customer_data_preprocessing.csv")
print("5 dòng đầu:\n", df.head())
print("\nKích thước:", df.shape)
print("\nKiểu dữ liệu:\n", df.dtypes)
print("\nThống kê mô tả:\n", df.describe(include="all"))

missing = pd.DataFrame({
    "so_luong": df.isna().sum(),
    "ty_le_%": (df.isna().mean() * 100).round(2),
})
print("\nMissing Values:\n", missing)

# ===== B. CHẤT LƯỢNG DỮ LIỆU =====
print("\nSố dòng trùng hoàn toàn:", df.duplicated().sum())
print("Số customer_id bị lặp:", df["customer_id"].duplicated().sum())

# Xóa bản ghi trùng
df = df.drop_duplicates().reset_index(drop=True)

# Chuẩn hóa chữ: bỏ khoảng trắng thừa, đưa về chữ thường rồi ánh xạ
df["gender"] = df["gender"].str.strip().str.lower().map(
    {"male": "Male", "m": "Male", "nam": "Male",
     "female": "Female", "f": "Female", "nữ": "Female"})
df["city"] = df["city"].str.strip().replace({"HCMC": "Ho Chi Minh City"})
df["membership"] = df["membership"].str.strip().str.title()

for col in ["gender", "city", "membership"]:
    print("\n", df[col].value_counts(dropna=False))

# ===== C. LÀM SẠCH =====
num_cols = ["age", "annual_income_million_vnd", "spending_score", "visits_per_month"]
cat_cols = ["gender", "city", "membership"]

# Quy tắc giá trị hợp lệ (NaN được xét riêng)
invalid = {
    "age": (df["age"] < 18) | (df["age"] > 100),
    # thu nhập phải > 0; 999 được xem là mã giữ chỗ (giả định)
    "annual_income_million_vnd": (df["annual_income_million_vnd"] <= 0)
                                 | (df["annual_income_million_vnd"] == 999),
    "spending_score": (df["spending_score"] < 0) | (df["spending_score"] > 100),
    "visits_per_month": df["visits_per_month"] < 0,
}

# Đánh dấu giá trị không hợp lệ thành NaN (không xóa cả dòng)
for col, mask in invalid.items():
    print(f"\nKhông hợp lệ ở {col}:\n", df.loc[mask, ["customer_id", col]])
    df.loc[mask, col] = np.nan

# Chia train/test TRƯỚC khi tính bất kỳ giá trị nào từ dữ liệu
X = df[num_cols + cat_cols]          # không dùng customer_id
X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)

# Điền thiếu: số dùng median, phân loại dùng mode (chỉ học từ tập train)
df_clean = df.copy()
df_clean[num_cols] = df_clean[num_cols].fillna(X_train[num_cols].median())
df_clean[cat_cols] = df_clean[cat_cols].fillna(X_train[cat_cols].mode().iloc[0])

print("\nMissing sau làm sạch:\n", df_clean.isna().sum())
print("Trùng sau làm sạch:", df_clean.duplicated().sum())
df_clean.to_csv("customer_data_cleaned.csv", index=False)

# ===== D. ENCODING & SCALING =====
# fit trên train, transform cho toàn bộ dữ liệu
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
scaler = StandardScaler()
encoder.fit(df_clean.loc[X_train.index, cat_cols])
scaler.fit(df_clean.loc[X_train.index, num_cols])

encoded = pd.DataFrame(encoder.transform(df_clean[cat_cols]),
                       columns=encoder.get_feature_names_out(cat_cols))
scaled = pd.DataFrame(scaler.transform(df_clean[num_cols]), columns=num_cols)
df_transformed = pd.concat([scaled, encoded], axis=1)
print("\nDữ liệu sau biến đổi:\n", df_transformed.head())

# ===== E. PIPELINE =====
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
cat_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore")),
])
preprocessor = ColumnTransformer([
    ("num", num_pipeline, num_cols),
    ("cat", cat_pipeline, cat_cols),
])

X_train_ready = preprocessor.fit_transform(X_train)   # chỉ fit trên train
X_test_ready = preprocessor.transform(X_test)         # test chỉ transform

print("\nX_train:", X_train.shape, "->", X_train_ready.shape)
print("X_test :", X_test.shape, "->", X_test_ready.shape)
print("Đặc trưng:", list(preprocessor.get_feature_names_out()))