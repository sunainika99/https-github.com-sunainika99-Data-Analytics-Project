# DAB 111 Data Analytics Project: E-Commerce Orders Dashboard

End-to-end data project: messy e-commerce dataset is explored, cleaned, stored in a SQLite database, and displayed in a Flask web application with a dynamic table and a chart.

## Project description

- **Week 1:** explored the raw data and documented its quality problems.
- **Week 2:** cleaned the data, exported it to a CSV, and loaded it into a SQLite database with an explicit table design.
- **Week 3:** built a Flask website that reads the database, shows the records in a table on button click, and draws a chart from the database values.

## Dataset

- **Source:** Kaggle, [Messy E-Commerce Sales Data](https://www.kaggle.com/datasets/kandeeldev/messy-e-commerce-sales-data) (`kandeeldev/messy-e-commerce-sales-data`)
- **Raw data:** 103 rows and 11 columns, with missing values, duplicate orders, text in numeric columns, inconsistent category labels, and impossible values such as negative totals.
- **Cleaned data:** 83 rows and 5 columns. Duplicates were removed, types fixed, categories standardised, `Total` recomputed as `Quantity x Price`, and rows that could not be repaired (missing or negative values) were dropped instead of being filled with invented numbers.

## Selected columns

| Column | Description |
|---|---|
| `order_id` | Unique order number (primary key) |
| `order_date` | Date of the order (YYYY-MM-DD) |
| `category` | Product category: Books, Home, Clothing, Sports or Electronics |
| `status` | Order status: Processing, Shipped, Delivered, Returned or Cancelled |
| `total` | Order value (Quantity x Price) |

## Database structure

**Database:** `database/project.db` | **Table:** `orders`

| Column | SQLite type | Constraint |
|---|---|---|
| order_id | TEXT | PRIMARY KEY, NOT NULL |
| order_date | TEXT | NOT NULL |
| category | TEXT | NOT NULL |
| status | TEXT | NOT NULL |
| total | REAL | NOT NULL, CHECK(total > 0) |

## Features

- **Show Records** button that loads all 83 orders from the database into an HTML table.
- **Bar chart** (Chart.js) of total order value by category, built from a `GROUP BY` query on the database.
- **Show Summary by Status** button (bonus) that shows the number of orders, total value and average order for each status.
- Read-only database connection, so the website cannot change the data.
- A "No records found." message if a table is empty.

## Project structure

```text
Data-Analytics-Project/
├── data_preprocessing/
│   ├── original_dataset.csv
│   ├── cleaned_dataset.csv
│   ├── data_exploration_week_1.ipynb
│   └── data_cleaning_week_2.ipynb
├── database/
│   └── project.db
├── website/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   └── style.css
│   └── screenshots/
│       ├── Order Records.png
│       ├── Order Value by Category.png
│       └── Summary by Order Status.png
├── README.md
└── requirements.txt


## Screenshots

**Before screenshot**
![Home Page](website/screenshots/Home%20Page.png)

**Order records table**

![Order Records](website/screenshots/Order%20Records.png)

**Total order value by category**

![Order Value by Category](website/screenshots/Order%20Value%20by%20Category.png)

**Summary by order status**

![Summary by Order Status](website/screenshots/Summary%20by%20Order%20Status.png)
