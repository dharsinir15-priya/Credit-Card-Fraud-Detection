
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_creditcard.csv")

# Set graph style
sns.set_style("whitegrid")

# GRAPH 1: Normal vs Fraud Transactions
plt.figure(figsize=(7, 5))

sns.countplot(x="Class", data=data)

plt.title("Normal vs Fraud Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")
plt.xticks([0, 1], ["Normal", "Fraud"])

plt.savefig("graphs/transaction_count.png")
plt.show()


# GRAPH 2: Transaction Amount Distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=data,
    x="Amount",
    hue="Class",
    bins=50,
    log_scale=(False, True)
)

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency (log scale)")

plt.savefig("graphs/transaction_amount.png")
plt.show()


# GRAPH 3: Correlation Heatmap
plt.figure(figsize=(12, 9))

correlation = data.corr()

sns.heatmap(
    correlation,
    cmap="coolwarm",
    linewidths=0.1
)

plt.title("Credit Card Transaction Correlation")

plt.savefig("graphs/correlation_heatmap.png")
plt.show()

print("All three graphs created successfully!")
