# 🍽️ Restaurant Data Intelligence: From EDA to Interactive Dashboard

### Overview
This project is based on real-world Zomato restaurant data.  
The goal was to clean, analyze, and visualize restaurant trends across cities and cuisines — and then turn those insights into an interactive Power BI dashboard.

---

### Objectives
- Clean and prepare raw Zomato data for analysis.  
- Perform exploratory data analysis (EDA) using Python.  
- Visualize key insights about restaurants, cuisines, and pricing.  
- Build an interactive Power BI dashboard for business insights.

---

### Tools Used
- **Python:** Pandas, Matplotlib, Seaborn  
- **Power BI:** For building the interactive dashboard  
- **Dataset Source:** Public Zomato dataset from Kaggle  

---

### Project Structure
Restaurant-Data-Intelligence/
│
├── data/
│ ├── zomato.csv
│ ├── cleaned_restaurant_data.csv
│
├── visuals/
│ ├── top_10_cities.png
│ ├── top_10_cuisines.png
│ ├── rating_vs_online_order.png
│ ├── price_range_distribution.png
│ ├── cost_vs_rating_scatter.png
│ ├── rating_vs_table_booking.png
│
├── dashboard/
│ └── restaurant_dashboard.pbix
│
├── scripts/
│ └── zomato_eda.py
│
└── README.md


---

### Key Insights from EDA
- **Top Cities:** Bengaluru, Delhi, and Mumbai have the highest number of restaurants.  
- **Top Cuisines:** North Indian, Chinese, and Fast Food are the most popular cuisines.  
- **Online Ordering:** Restaurants offering online delivery have slightly better ratings.  
- **Price vs Rating:** Higher cost doesn’t always mean higher rating — customer experience matters more.  
- **Price Segments:** Majority of restaurants fall in the mid-range category (₹300–₹700).

---

### Power BI Dashboard
The dashboard includes:
- **KPIs:** Total Restaurants, Average Rating  
- **Bar Charts:** Top Cities & Top Cuisines  
- **Donut Chart:** Online Delivery availability  
- **Scatter Plot:** Cost for Two vs. Rating  
- **Slicers:** Filters for City, Cuisine, and Price Range  

File: `dashboard/restaurant_dashboard.pbix`

---

### How to Run the Project
1. Clone this repository:
   ```bash
   git clone https://github.com/<v3shwas>/Restaurant-Data-Intelligence.git


Run the Python EDA script:

python scripts/zomato_eda.py


Open the Power BI file:

dashboard/restaurant_dashboard.pbix


You’ll find all generated visualizations in the visuals/ folder.

About

This project combines data cleaning, EDA, and dashboard building — showing end-to-end analytics workflow.
It’s a great example of how data can be turned into business insights using Python and Power BI.

Contact

Author: Vishwas
📧 : vishwassy@gmail.com

“Turning restaurant data into meaningful business insights.”