from pathlib import Path
import pandas as pd
import mlxtend
import matplotlib.pyplot as plt

# print("Pandas:", pd.__version__)
# print("Mlxtend:", mlxtend.__version__)



# Bước 1: Đọc dữ liệu

transactions = []

file_path = Path(__file__).parent / "groceries.csv"

with open(file_path, encoding="utf-8") as file:

    for line in file:

        line = line.strip()

        if line:
            transactions.append(line.split(","))

print("Tổng số giao dịch:", len(transactions))

print("5 giao dịch đầu tiên:")

for transaction in transactions[:5]:
    print(transaction)



# Bước 2: Mã hóa dữ liệu giao dịch

from mlxtend.preprocessing import TransactionEncoder

te = TransactionEncoder()

array = te.fit(transactions).transform(transactions)



# Bước 3: Chuyển thành DataFrame

df = pd.DataFrame(
    array,
    columns=te.columns_
)

print(df.head())

# Bước 4: Tính Support

support = df.mean()

support = support.sort_values(
    ascending=False
)

print(support.head(10))
import matplotlib.pyplot as plt

top_10 = support.head(10)

plt.figure(figsize=(10, 5))

top_10.plot(kind="bar")

plt.title("Top 10 sản phẩm phổ biến nhất")

plt.xlabel("Tên sản phẩm")

plt.ylabel("Support")

plt.xticks(rotation=45)

plt.tight_layout()

# plt.show()


from mlxtend.frequent_patterns import apriori

# Find frequent itemsets
frequent_itemsets = apriori(
    df,
    min_support=0.05,
    use_colnames=True
)

# Display frequent itemsets
print(frequent_itemsets)

# Count frequent itemsets
print("Total frequent itemsets:", len(frequent_itemsets))


# Sort by support in descending order
frequent_itemsets = frequent_itemsets.sort_values(
    by="support",
    ascending=False
)

print(frequent_itemsets.head(10))
# Experiment 1
itemsets_1 = apriori(
    df,
    min_support=0.05,
    use_colnames=True
)

# Experiment 2
itemsets_2 = apriori(
    df,
    min_support=0.03,
    use_colnames=True
)

# Experiment 3
itemsets_3 = apriori(
    df,
    min_support=0.01,
    use_colnames=True
)

print("Support 0.05:", len(itemsets_1))
print("Support 0.03:", len(itemsets_2))
print("Support 0.01:", len(itemsets_3))


from mlxtend.frequent_patterns import association_rules

rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.3
)

print(rules)

rules_view = rules[
    [
        "antecedents",
        "consequents",
        "support",
        "confidence",
        "lift"
    ]
]

rules_view = rules_view.sort_values(
    by="confidence",
    ascending=False
)

print(rules_view.head(10))


# Bước 5: Tổng hợp kết quả thử nghiệm Min Support

experiment_results = [
    {
        "Min Support": 0.05,
        "Total Itemsets": len(itemsets_1)
    },
    {
        "Min Support": 0.03,
        "Total Itemsets": len(itemsets_2)
    },
    {
        "Min Support": 0.01,
        "Total Itemsets": len(itemsets_3)
    }
]

# Convert list into DataFrame
result_df = pd.DataFrame(experiment_results)

print("\n===== EXPERIMENT SUMMARY =====")
print(result_df.to_string(index=False))


# Bước 6: Vẽ biểu đồ so sánh

plt.figure(figsize=(10, 5))

plt.plot(
    result_df["Min Support"],
    result_df["Total Itemsets"],
    marker="o"
)

plt.title("Effect of Min Support on Frequent Itemsets")
plt.xlabel("Minimum Support")
plt.ylabel("Number of Frequent Itemsets")

plt.gca().invert_xaxis()
plt.grid(True)

plt.tight_layout()
plt.show()