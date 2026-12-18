from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# Đường dẫn file dữ liệu cùng thư mục với file .py
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "retail_transactions.csv"

# ==========================================
# NHIỆM VỤ 1: Đọc dữ liệu
# ==========================================
transactions = []
with open(DATA_PATH, encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line:
            items = [item.strip() for item in line.split(",") if item.strip()]
            transactions.append(items)

print("=== NHIỆM VỤ 1: ĐỌC DỮ LIỆU ===")
print("Tổng số giao dịch:", len(transactions))
print("5 giao dịch đầu tiên:")
for i, t in enumerate(transactions[:5], start=1):
    print(f"  {i}: {t}")

# ==========================================
# NHIỆM VỤ 2: Mã hóa dữ liệu (TransactionEncoder)
# ==========================================
te = TransactionEncoder()
array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(array, columns=te.columns_)

print("\n=== NHIỆM VỤ 2: MÃ HÓA DỮ LIỆU ===")
print("Kích thước DataFrame:", df.shape)
print(df.head())

# ==========================================
# NHIỆM VỤ 3: Phân tích Support & Biểu đồ Top 10
# ==========================================
support = df.mean().sort_values(ascending=False)
top10_support = support.head(10)

print("\n=== NHIỆM VỤ 3: TOP 10 SẢN PHẨM (SUPPORT) ===")
print(top10_support)

plt.figure(figsize=(10, 5))
top10_sorted = top10_support.sort_values(ascending=True)
plt.barh(top10_sorted.index, top10_sorted.values, color="#2b6cb0")
plt.title("Top 10 sản phẩm phổ biến nhất (Support)")
plt.xlabel("Support")
plt.ylabel("Sản phẩm")
for i, v in enumerate(top10_sorted.values):
    plt.text(v + 0.005, i, f"{v:.3f}", va="center")
plt.xlim(0, top10_support.max() + 0.06)
plt.tight_layout()
plt.savefig(BASE_DIR / "top10_support.png", dpi=150)
plt.show()

# ==========================================
# NHIỆM VỤ 4: Apriori (min_support = 0.05)
# ==========================================
freq_05 = apriori(df, min_support=0.05, use_colnames=True)
print("\n=== NHIỆM VỤ 4: APRIORI (min_support = 0.05) ===")
print("Số lượng Frequent Itemsets:", len(freq_05))
print("Top 10 tập mục có Support cao nhất:")
print(freq_05.sort_values("support", ascending=False).head(10))

# ==========================================
# NHIỆM VỤ 5: Thử nghiệm các ngưỡng Min Support
# ==========================================
thresholds = [0.10, 0.05, 0.03, 0.02, 0.01]
exp_results = []
for th in thresholds:
    fi = apriori(df, min_support=th, use_colnames=True)
    exp_results.append({"min_support": th, "num_itemsets": len(fi)})

exp_df = pd.DataFrame(exp_results)
print("\n=== NHIỆM VỤ 5: THỬ NGHIỆM MIN SUPPORT ===")
print(exp_df.to_string(index=False))

plt.figure(figsize=(8, 5))
plt.plot(exp_df["min_support"], exp_df["num_itemsets"], marker="o", linewidth=2, markersize=8, color="#dd6b20")
plt.title("Ảnh hưởng của Min Support đến số lượng Frequent Itemsets")
plt.xlabel("Min Support")
plt.ylabel("Số lượng Frequent Itemsets")
for x, y in zip(exp_df["min_support"], exp_df["num_itemsets"]):
    plt.annotate(str(y), (x, y), textcoords="offset points", xytext=(0, 8), ha="center")
plt.gca().invert_xaxis()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(BASE_DIR / "min_support_impact.png", dpi=150)
plt.show()

# ==========================================
# NHIỆM VỤ 6: Sinh luật (confidence >= 0.30)
# ==========================================
rules = association_rules(freq_05, metric="confidence", min_threshold=0.30)
rules_display = rules[["antecedents", "consequents", "support", "confidence", "lift"]].copy()
rules_display["antecedents"] = rules_display["antecedents"].apply(lambda x: ", ".join(sorted(x)))
rules_display["consequents"] = rules_display["consequents"].apply(lambda x: ", ".join(sorted(x)))

print("\n=== NHIỆM VỤ 6: SINH LUẬT (min_confidence = 0.30) ===")
print("Tổng số luật sinh ra:", len(rules_display))
print(rules_display.head(10).to_string(index=False))

# ==========================================
# NHIỆM VỤ 7: Lọc luật Lift > 1 và sắp xếp giảm dần
# ==========================================
rules_lift = rules_display[rules_display["lift"] > 1].sort_values("lift", ascending=False)
print("\n=== NHIỆM VỤ 7: LUẬT CÓ LIFT > 1 ===")
print("Số luật có Lift > 1:", len(rules_lift))
print(rules_lift.head(10).to_string(index=False))
