import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ------------------------
# 1. Generate synthetic data
# ------------------------
np.random.seed(42)
products = ["Product A", "Product B", "Product C", "Product D", "Product E"]
regions = ["North", "South", "East", "West"]

# Create realistic sales data (100 rows)
data = {
    "Product": np.random.choice(products, 100),
    "Region": np.random.choice(regions, 100),
    "Sales": np.random.normal(loc=50000, scale=10000, size=100).astype(int)
}

df = pd.DataFrame(data)

# ------------------------
# 2. Set professional styling
# ------------------------
sns.set_style("whitegrid")
sns.set_context("talk")  # Bigger fonts for presentation

# ------------------------
# 3. Create barplot
# ------------------------
plt.figure(figsize=(8, 8))  # 8x8 inches @ 64 DPI = 512x512 px
ax = sns.barplot(
    data=df,
    x="Product",
    y="Sales",
    hue="Region",
    palette="Set2",
    estimator="mean",
    errorbar=None
)

# ------------------------
# 4. Customize chart
# ------------------------
ax.set_title("Average Product Sales by Region", fontsize=16, weight="bold")
ax.set_xlabel("Product", fontsize=12)
ax.set_ylabel("Average Sales", fontsize=12)

# Rotate x-axis labels if needed
plt.xticks(rotation=0)

# ------------------------
# 5. Save chart as PNG (exactly 512x512 px)
# ------------------------
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
