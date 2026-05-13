# ============================================================
# Customer Sales Analysis Project
# Tools: Python, Pandas, Matplotlib, Seaborn
# Dataset: Superstore Sales (Kaggle)
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── STEP 1: LOAD DATA ────────────────────────────────────────
# Download dataset from:
# https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
# Save as 'Sample - Superstore.csv' in the same folder as this script.

df = pd.read_csv('Sample - Superstore.csv', encoding='latin-1')
print("✅ Data Loaded!")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns\n")

# ── STEP 2: DATA CLEANING ────────────────────────────────────
print("🔍 Checking for missing values...")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Convert date columns
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date']  = pd.to_datetime(df['Ship Date'])

# Extract useful time features
df['Year']  = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month Name'] = df['Order Date'].dt.strftime('%b')

# Drop duplicates if any
before = len(df)
df.drop_duplicates(inplace=True)
print(f"\n✅ Removed {before - len(df)} duplicate rows.")
print(f"   Clean dataset: {df.shape[0]} rows\n")

# ── STEP 3: EXPLORATORY DATA ANALYSIS (EDA) ──────────────────
print("📊 Key Business Metrics:")
print(f"   Total Sales   : ${df['Sales'].sum():,.2f}")
print(f"   Total Profit  : ${df['Profit'].sum():,.2f}")
print(f"   Profit Margin : {(df['Profit'].sum()/df['Sales'].sum()*100):.2f}%")
print(f"   Total Orders  : {df['Order ID'].nunique()}")
print(f"   Unique Customers: {df['Customer ID'].nunique()}\n")

# ── STEP 4: VISUALIZATIONS ───────────────────────────────────
sns.set_theme(style='whitegrid', palette='muted')
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Customer Sales Analysis Dashboard', fontsize=20, fontweight='bold', y=1.01)

# --- Chart 1: Sales by Category ---
cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
axes[0, 0].bar(cat_sales.index, cat_sales.values, color=['#2196F3', '#4CAF50', '#FF5722'])
axes[0, 0].set_title('Total Sales by Category', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('Category')
axes[0, 0].set_ylabel('Sales ($)')
axes[0, 0].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for i, v in enumerate(cat_sales.values):
    axes[0, 0].text(i, v + 1000, f'${v:,.0f}', ha='center', fontsize=10)

# --- Chart 2: Monthly Sales Trend ---
monthly = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()
for year in monthly['Year'].unique():
    data = monthly[monthly['Year'] == year]
    axes[0, 1].plot(data['Month'], data['Sales'], marker='o', label=str(year))
axes[0, 1].set_title('Monthly Sales Trend by Year', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('Month')
axes[0, 1].set_ylabel('Sales ($)')
axes[0, 1].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
axes[0, 1].legend(title='Year')
axes[0, 1].set_xticks(range(1, 13))
axes[0, 1].set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun',
                             'Jul','Aug','Sep','Oct','Nov','Dec'])

# --- Chart 3: Profit by Region ---
region_profit = df.groupby('Region')['Profit'].sum().sort_values()
colors = ['#f44336' if v < 0 else '#4CAF50' for v in region_profit.values]
axes[1, 0].barh(region_profit.index, region_profit.values, color=colors)
axes[1, 0].set_title('Total Profit by Region', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Profit ($)')
axes[1, 0].xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
axes[1, 0].axvline(0, color='black', linewidth=0.8)

# --- Chart 4: Sales vs Profit Scatter ---
axes[1, 1].scatter(df['Sales'], df['Profit'],
                   alpha=0.4, c=df['Discount'], cmap='RdYlGn_r', s=20)
axes[1, 1].set_title('Sales vs Profit (color = Discount)', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('Sales ($)')
axes[1, 1].set_ylabel('Profit ($)')
axes[1, 1].axhline(0, color='red', linewidth=0.8, linestyle='--')
sm = plt.cm.ScalarMappable(cmap='RdYlGn_r', norm=plt.Normalize(df['Discount'].min(), df['Discount'].max()))
plt.colorbar(sm, ax=axes[1, 1], label='Discount')

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=150, bbox_inches='tight')
print("✅ Dashboard saved as 'sales_dashboard.png'")
plt.show()

# ── STEP 5: KEY INSIGHTS ─────────────────────────────────────
print("\n📌 KEY INSIGHTS:")
print("─" * 50)

top_cat = cat_sales.idxmax()
print(f"1. '{top_cat}' is the highest revenue category.")

best_region = df.groupby('Region')['Profit'].sum().idxmax()
worst_region = df.groupby('Region')['Profit'].sum().idxmin()
print(f"2. '{best_region}' is the most profitable region.")
print(f"3. '{worst_region}' region needs attention (lowest profit).")

high_discount = df[df['Discount'] > 0.4]
print(f"4. {len(high_discount)} orders had >40% discount — often leading to losses.")

top_sub = df.groupby('Sub-Category')['Profit'].sum().idxmax()
worst_sub = df.groupby('Sub-Category')['Profit'].sum().idxmin()
print(f"5. '{top_sub}' sub-category is most profitable.")
print(f"6. '{worst_sub}' sub-category is losing money — investigate pricing.")

print("\n✅ Analysis Complete! Check 'sales_dashboard.png' for visuals.")

# ── STEP 6: TOP 10 CUSTOMERS ─────────────────────────────────
fig2, ax = plt.subplots(figsize=(10, 6))
top_customers = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
bars = ax.barh(top_customers.index, top_customers.values, color='#2196F3')
ax.set_title('Top 10 Customers by Sales', fontsize=16, fontweight='bold')
ax.set_xlabel('Total Sales ($)')
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.invert_yaxis()
for bar, val in zip(bars, top_customers.values):
    ax.text(val + 200, bar.get_y() + bar.get_height()/2,
            f'${val:,.0f}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('top_customers.png', dpi=150, bbox_inches='tight')
print("✅ Top customers chart saved as 'top_customers.png'")
plt.show()

top_customer_name = top_customers.idxmax()
print(f"\n🏆 Top customer: '{top_customer_name}' with ${top_customers.max():,.2f} in sales")
