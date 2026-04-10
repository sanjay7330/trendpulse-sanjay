
import pandas as pd
import os

# reading file from data folder 
file_name = "data/trends_20260410.json"

# load json into dataframe
data = pd.read_json(file_name)

print("Total stories loaded:", len(data))




# remove duplicate rows based on post_id
data = data.drop_duplicates(subset="post_id")
print("After removing duplicates:", len(data))


# remove rows where important values are missing
data = data.dropna(subset=["post_id", "title", "score"])
print("After removing missing values:", len(data))


# convert columns to integer type
data["score"] = data["score"].astype(int)
data["num_comments"] = data["num_comments"].astype(int)


# remove stories with very low score
data = data[data["score"] >= 5]
print("After filtering low score:", len(data))


# remove extra spaces in title column
data["title"] = data["title"].str.strip()


# -------- saving file -------- #

# make sure folder exists
if not os.path.exists("data"):
    os.mkdir("data")

output = "data/trends_clean.csv"

data.to_csv(output, index=False)

print("\nCleaned data saved to:", output)
print("Total rows saved:", len(data))


# -------- summary -------- #

print("\nCategory wise count:")
print(data["category"].value_counts())