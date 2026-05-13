# Customer Sales Analysis

A data analysis project I built to explore real retail sales data and find meaningful business insights using Python.

---

## Why I built this

I wanted to work on something that felt like a real business problem — not just a toy dataset. Sales data made sense because every company cares about revenue, profit, and customer behaviour. I was curious to see what the numbers actually say when you dig into them.

---

## What I found

After analysing nearly 10,000 orders, here's what stood out:

- **Technology products bring in the most revenue** — but that doesn't always mean the most profit
- **The West region is the most profitable** while the Central region is quietly underperforming
- **Heavy discounts are hurting the business** — 933 orders with discounts above 40% almost always ended in a loss. This one genuinely surprised me
- **Copiers are the hidden gem** of the product lineup — small volume, high profit
- **Tables are losing money despite decent sales** — a classic case of pricing not covering costs
- **Sales spike every Q4** — the holiday effect is real and very visible in the data

---

## Charts I created

1. **Sales by Category** — which product category drives the most revenue
2. **Monthly Sales Trend** — how sales have grown year over year
3. **Profit by Region** — spotting which regions are actually making money
4. **Sales vs Profit Scatter** — visualising how discounts destroy profit margins
5. **Top 10 Customers by Sales** — identifying the most valuable customers

---

## Tools used

- **Python** — core language
- **Pandas** — loading, cleaning, and slicing the data
- **Matplotlib & Seaborn** — building all the charts
- **Jupyter Notebook** — where I explored and documented everything

---

## How to run it

Download the `sales_analysis.py` file from this repo and place it in a folder on your computer along with the dataset.

**1. Get the dataset**

Download the Superstore dataset from [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) and place `Sample - Superstore.csv` in the same folder as `sales_analysis.py`.

**2. Install the dependencies**
```bash
pip install pandas matplotlib seaborn jupyter
```

**3. Run it**
```bash
python sales_analysis.py
```

Or open in Jupyter:
```bash
jupyter notebook
```
Then in a cell:
```python
exec(open('sales_analysis.py', encoding='utf-8').read())
```

---

## Project structure

```
customer-sales-analysis/
│
├── sales_analysis.py        # Main analysis script
├── sales_dashboard.png      # 4-chart dashboard output
├── top_customers.png        # Top 10 customers chart
└── README.md                # You're reading it
```

---

## What I learned

This project taught me more than I expected. Cleaning dates, extracting month and year features, and grouping data by multiple dimensions were things I hadn't done before. The discount vs profit scatter chart was the most interesting to build — you can literally see the business losing money as discount rates go up.

If I were to extend this, I'd look at predicting which customers are likely to churn based on their order frequency and average order value.

---

## Dataset

- Source: [Kaggle — Superstore Sales Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- ~10,000 rows covering orders, customers, regions, categories, sales, profit and discounts

---
