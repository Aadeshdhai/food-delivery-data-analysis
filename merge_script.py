import pandas as pd
import json
import re

# Read orders.csv
orders_df = pd.read_csv('../Downloads/orders.csv')

# Read users.json
with open('../Downloads/users.json', 'r') as f:
    users_data = json.load(f)
users_df = pd.DataFrame(users_data)

# Parse restaurants.sql
restaurants_data = []
with open('../Downloads/restaurants.sql', 'r') as f:
    for line in f:
        if line.startswith('INSERT INTO restaurants VALUES'):
            # Extract values using regex
            match = re.search(r'VALUES\s*\((.*?)\);', line)
            if match:
                values = match.group(1)
                # Split by comma, but handle strings
                parts = re.split(r',\s*(?=(?:[^\'"]*[\'"][^\'"]*[\'"])*[^\'"]*$)', values)
                parts = [p.strip().strip("'\"") for p in parts]
                if len(parts) == 4:
                    restaurants_data.append({
                        'restaurant_id': int(parts[0]),
                        'restaurant_name': parts[1],
                        'cuisine': parts[2],
                        'rating': float(parts[3])
                    })

restaurants_df = pd.DataFrame(restaurants_data)

# Perform left joins
merged_df = pd.merge(orders_df, users_df, on='user_id', how='left')
merged_df = pd.merge(merged_df, restaurants_df, on='restaurant_id', how='left')

# Save to CSV
merged_df.to_csv('final_food_delivery_dataset.csv', index=False)

print("Merged dataset saved to final_food_delivery_dataset.csv")
