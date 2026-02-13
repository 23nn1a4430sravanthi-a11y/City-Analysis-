import pandas as pd

# ===== Step 1: Load Dataset =====
# Make sure your CSV file is in the same folder
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Identify City with Highest Number of Restaurants =====
city_counts = df['City'].value_counts()

top_city_restaurants = city_counts.idxmax()
top_city_count = city_counts.max()

print("===== City with Highest Number of Restaurants =====")
print(f"{top_city_restaurants} : {top_city_count} restaurants")

# ===== Step 3: Calculate Average Rating for Each City =====
city_avg_rating = df.groupby('City')['Aggregate rating'].mean()

print("\n===== Average Rating for Each City =====")
print(city_avg_rating.sort_values(ascending=False))

# ===== Step 4: City with Highest Average Rating =====
highest_avg_city = city_avg_rating.idxmax()
highest_avg_rating = city_avg_rating.max()

print("\n===== City with Highest Average Rating =====")
print(f"{highest_avg_city} : {highest_avg_rating:.2f} average rating")

# ===== Step 5: Save Results =====
result1 = pd.DataFrame({
    "City": city_counts.index,
    "Number of Restaurants": city_counts.values
})

result2 = pd.DataFrame({
    "City": city_avg_rating.index,
    "Average Rating": city_avg_rating.values
})

result1.to_csv("city_restaurant_counts.csv", index=False)
result2.to_csv("city_average_ratings.csv", index=False)

print("\nResults saved as:")
print("city_restaurant_counts.csv")
print("city_average_ratings.csv")
