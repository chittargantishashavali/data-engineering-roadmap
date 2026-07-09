import json

with open("data/raw/users.json", "r") as file:
    users = json.load(file)

clean_users = []

for user in users:
    clean_users.append({
        "id": user["id"],
        "name": user["name"],
        "email": user["email"]
    })

with open("data/raw/users_clean.json", "w") as file:
    json.dump(clean_users, file, indent=4)

print("Transformation completed!")
from sqlalchemy import create_engine
import pandas as pd

# Convert cleaned data to a DataFrame
df = pd.DataFrame(clean_users)

# Replace YOUR_PASSWORD with the password you created during PostgreSQL installation
engine = create_engine("postgresql://postgres:MyETL%402026@localhost:5432/postgres")

# Load data into the users table
df.to_sql("users", engine, if_exists="append", index=False)

print("Data loaded successfully into PostgreSQL!")