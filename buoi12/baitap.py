from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# =========================================================
# TÌM ĐƯỜNG DẪN FILE DỮ LIỆU
# =========================================================
BASE_DIR = Path(__file__).resolve().parent
candidates = [
    BASE_DIR / "customer_data_preprocessing_lab.csv",
    BASE_DIR / "customer_data_preprocessing.csv",
]
DATA_PATH = next((p for p in candidates if p.exists()), candidates[1])

# =========================================================
# PHẦN A: KHÁM PHÁ DỮ LIỆU (EDA)
# =========================================================
df = pd.read_csv(DATA_PATH)

print("=== PHẦN A: KHÁM PHÁ DỮ LIỆU ===")
print("Kích thước dữ liệu:", df.shape)
print("\n5 dòng đầu tiên:")
print(df.head())
print("\nKiểu dữ liệu:")
print(df.dtypes)
print("\nThống kê mô tả (cột số):")
print(df.describe())

missing_summary = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_percent": (df.isna().mean() * 100).round(2)
})
print("\nMissing Values từng cột:")
print(missing_summary)

# =========================================================
# PHẦN B: KIỂM TRA CHẤT LƯỢNG DỮ LIỆU
# =========================================================
print("\n=== PHẦN B: CHẤT LƯỢNG DỮ LIỆU ===")
print("Số dòng trùng hoàn toàn:", df.duplicated().sum())
print("Số mã customer_id trùng:", df["customer_id"].duplicated().sum())

# Kiểm tra các giá trị phân loại không nhất quán
for col in ["gender", "city", "membership"]:
    print(f"\nGiá trị duy nhất trong '{col}':", df[col].value_counts(dropna=False).to_dict())

# Kiểm tra các giá trị số bất hợp lý
print("\nCác dòng age bất hợp lý (< 0 hoặc > 100):")
print(df[(df["age"] < 0) | (df["age"] > 100)])
print("\nCác dòng annual_income_million_vnd bất hợp lý (< 0 hoặc > 500):")
print(df[(df["annual_income_million_vnd"] < 0) | (df["annual_income_million_vnd"] > 500)])
print("\nCác dòng spending_score bất hợp lý (< 0 hoặc > 100):")
print(df[(df["spending_score"] < 0) | (df["spending_score"] > 100)])
print("\nCác dòng visits_per_month bất hợp lý (< 0):")
print(df[df["visits_per_month"] < 0])

# =========================================================
# PHẦN C: LÀM SẠCH DỮ LIỆU
# =========================================================
df_clean = df.copy()

# 1. Xóa bản ghi trùng hoàn toàn
df_clean = df_clean.drop_duplicates().reset_index(drop=True)

# 2. Chuẩn hóa cách ghi cột phân loại
gender_map = {
    "male": "Male", "m": "Male", "nam": "Male",
    "female": "Female", "f": "Female", "nu": "Female", "nữ": "Female"
}
city_map = {
    "hcmc": "Ho Chi Minh City",
    "ho chi minh city": "Ho Chi Minh City",
    "ha noi": "Ha Noi",
    "da nang": "Da Nang",
    "can tho": "Can Tho"
}
membership_map = {
    "gold": "Gold",
    "silver": "Silver",
    "bronze": "Bronze"
}

df_clean["gender"] = df_clean["gender"].str.strip().str.lower().map(gender_map)
df_clean["city"] = df_clean["city"].str.strip().str.lower().map(city_map)
df_clean["membership"] = df_clean["membership"].str.strip().str.lower().map(membership_map)

# 3. Đánh dấu giá trị bất hợp lý thành NaN (không xóa dòng)
df_clean.loc[(df_clean["age"] < 0) | (df_clean["age"] > 100), "age"] = np.nan
df_clean.loc[
    (df_clean["annual_income_million_vnd"] < 0) | (df_clean["annual_income_million_vnd"] > 500),
    "annual_income_million_vnd"
] = np.nan
df_clean.loc[(df_clean["spending_score"] < 0) | (df_clean["spending_score"] > 100), "spending_score"] = np.nan
df_clean.loc[df_clean["visits_per_month"] < 0, "visits_per_month"] = np.nan

num_cols = ["age", "annual_income_million_vnd", "spending_score", "visits_per_month"]
cat_cols = ["gender", "city", "membership"]

print("\n=== PHẦN C: SAU KHI XÓA TRÙNG, CHUẨN HÓA & ĐÁNH DẤU NaN ===")
print("Kích thước:", df_clean.shape)
print("Missing Values trước khi điền:\n", df_clean.isna().sum())

# Xuất file customer_data_cleaned.csv (điền bằng median/mode để nộp file sạch)
df_export = df_clean.copy()
for col in num_cols:
    df_export[col] = df_export[col].fillna(df_export[col].median())
for col in cat_cols:
    df_export[col] = df_export[col].fillna(df_export[col].mode()[0])

output_csv = BASE_DIR / "customer_data_cleaned.csv"
df_export.to_csv(output_csv, index=False)
print(f"\nĐã lưu file sạch: {output_csv}")
print("Tổng Missing sau khi điền:", df_export.isna().sum().sum())
print("Tổng dòng trùng sau khi xử lý:", df_export.duplicated().sum())

# =========================================================
# PHẦN D & E: ENCODING, SCALING & PIPELINE (TRÁNH DATA LEAKAGE)
# Dùng df_clean (vẫn giữ NaN) để imputer/scaler chỉ fit trên tập train
# =========================================================
X = df_clean.drop(columns=["customer_id"])  # Không dùng customer_id làm đặc trưng
X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)

numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, num_cols),
    ("cat", categorical_pipeline, cat_cols)
])

# Fit CHỈ trên tập train, transform trên cả train và test
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

cat_feature_names = list(
    preprocessor.named_transformers_["cat"].named_steps["encoder"].get_feature_names_out(cat_cols)
)
all_feature_names = num_cols + cat_feature_names

print("\n=== PHẦN E: KẾT QUẢ PIPELINE ===")
print("X_train gốc:", X_train.shape, "-> sau biến đổi:", X_train_processed.shape)
print("X_test gốc:", X_test.shape, "-> sau biến đổi:", X_test_processed.shape)
print("Danh sách 13 cột đầu ra:", all_feature_names)
print("Còn NaN trong X_train_processed:", np.isnan(X_train_processed).any())
print("Còn NaN trong X_test_processed:", np.isnan(X_test_processed).any())
