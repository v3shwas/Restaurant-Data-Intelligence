import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
print("--- Project Phase 1: EDA Started ---")

# Load dataset
df = pd.read_csv("zomato.csv")
print("Dataset loaded successfully.\n")

# Basic info
print(df.head())
df.info()

# Data cleaning
df_cleaned = df.copy()

if 'Unnamed: 0.1' in df_cleaned.columns and 'Unnamed: 0' in df_cleaned.columns:
    df_cleaned.drop(['Unnamed: 0.1', 'Unnamed: 0'], axis=1, inplace=True)

df_cleaned.rename(columns={
    'restaurant name': 'restaurant_name',
    'restaurant type': 'restaurant_type',
    'rate (out of 5)': 'rating',
    'num of ratings': 'num_ratings',
    'avg cost (two people)': 'cost_for_two',
    'online_order': 'online_order',
    'table booking': 'table_booking',
    'cuisines type': 'cuisines',
    'area': 'area',
    'local address': 'city'
}, inplace=True)

# Handle missing values
df_cleaned['rating'].fillna(df_cleaned['rating'].mean(), inplace=True)
df_cleaned['cost_for_two'].fillna(df_cleaned['cost_for_two'].mean(), inplace=True)

# Remove duplicates
df_cleaned.drop_duplicates(inplace=True)

# Convert categorical yes/no columns
df_cleaned['online_order'] = df_cleaned['online_order'].map({'Yes': True, 'No': False})
df_cleaned['table_booking'] = df_cleaned['table_booking'].map({'Yes': True, 'No': False})

# Extract primary cuisine
df_cleaned['primary_cuisine'] = df_cleaned['cuisines'].apply(lambda x: x.split(',')[0].strip())

# Price range classification
bins = [0, 300, 700, 1500, float('inf')]
labels = ['Budget (0-300)', 'Mid-Range (301-700)', 'Expensive (701-1500)', 'Fine Dining (1500+)']
df_cleaned['price_range'] = pd.cut(df_cleaned['cost_for_two'], bins=bins, labels=labels, right=True)

df_cleaned.drop(['area', 'cuisines'], axis=1, inplace=True)

# Export cleaned data for Power BI
df_cleaned.to_csv("cleaned_restaurant_data.csv", index=False)
print("*** Cleaned data saved to 'cleaned_restaurant_data.csv' ***")

# --- EDA Visualizations ---
print("\nGenerating visualizations...")

# Top 10 cities
plt.figure(figsize=(10, 7))
top_cities = df_cleaned['city'].value_counts().head(10)
sns.barplot(y=top_cities.index, x=top_cities.values, palette="viridis")
plt.title('Top 10 Cities by Restaurant Count')
plt.xlabel('Number of Restaurants')
plt.ylabel('City')
plt.tight_layout()
plt.savefig('top_10_cities.png')
print("Saved: top_10_cities.png")

# Top cuisines
plt.figure(figsize=(10, 7))
top_cuisines = df_cleaned['primary_cuisine'].value_counts().head(10)
sns.barplot(y=top_cuisines.index, x=top_cuisines.values, palette="plasma")
plt.title('Top 10 Primary Cuisines')
plt.xlabel('Number of Restaurants')
plt.ylabel('Cuisine')
plt.tight_layout()
plt.savefig('top_10_cuisines.png')
print("Saved: top_10_cuisines.png")

# Online order vs rating
plt.figure(figsize=(8, 6))
sns.barplot(x='online_order', y='rating', data=df_cleaned, palette="coolwarm")
plt.title('Average Rating: Online Order vs No Online Order')
plt.xlabel('Online Order')
plt.ylabel('Average Rating')
plt.xticks(ticks=[False, True], labels=['No', 'Yes'])
plt.ylim(3.0, 4.0)
plt.tight_layout()
plt.savefig('rating_vs_online_order.png')
print("Saved: rating_vs_online_order.png")

# Price range distribution
plt.figure(figsize=(10, 6))
price_order = ['Budget (0-300)', 'Mid-Range (301-700)', 'Expensive (701-1500)', 'Fine Dining (1500+)']
sns.countplot(x='price_range', data=df_cleaned, order=price_order, palette="ocean")
plt.title('Restaurant Distribution by Price Range')
plt.xlabel('Price Range')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('price_range_distribution.png')
print("Saved: price_range_distribution.png")

# Cost vs rating
plt.figure(figsize=(10, 6))
sns.scatterplot(x='cost_for_two', y='rating', data=df_cleaned, alpha=0.4, hue='price_range')
plt.title('Cost vs Rating')
plt.xlabel('Cost for Two')
plt.ylabel('Rating')
plt.legend(title='Price Range')
plt.tight_layout()
plt.savefig('cost_vs_rating_scatter.png')
print("Saved: cost_vs_rating_scatter.png")

# Table booking vs rating
plt.figure(figsize=(8, 6))
sns.barplot(x='table_booking', y='rating', data=df_cleaned, palette="winter")
plt.title('Average Rating: Table Booking vs No Table Booking')
plt.xlabel('Table Booking')
plt.ylabel('Average Rating')
plt.xticks(ticks=[False, True], labels=['No', 'Yes'])
plt.ylim(3.0, 4.5)
plt.tight_layout()
plt.savefig('rating_vs_table_booking.png')
print("Saved: rating_vs_table_booking.png")

print("\nEDA complete. All plots saved.")
