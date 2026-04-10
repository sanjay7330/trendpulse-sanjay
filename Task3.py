import pandas as pd
import numpy as np
import os

# -------- Load Data -------- #

file_name = "data/trends_clean.csv"

data = pd.read_csv(file_name)

print("Loaded data:", data.shape)

print("\nFirst 5 rows:")
print(data.head())


# -------- Basic Information -------- #

avg_score = data["score"].mean()
avg_comments = data["num_comments"].mean()

print("\nAverage score:", avg_score)
print("Average comments:", avg_comments)


# -------- np Analysis -------- #

scores = data["score"].values

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print("Mean score:", mean_score)
print("Median score:", median_score)
print("Std deviation:", std_score)
print("Max score:", max_score)
print("Min score:", min_score)


# category with most stories
cat_counts = data["category"].value_counts()
top_cat = cat_counts.idxmax()

print("\nMost stories in:", top_cat, "(", cat_counts[top_cat], "stories )")


# story with most comments
max_comments_row = data.loc[data["num_comments"].idxmax()]

print("\nMost commented story:")
print(max_comments_row["title"], "-", max_comments_row["num_comments"], "comments")


# -------- ADD NEW COLUMNS -------- #

# engagement = comments / (score + 1)
data["engagement"] = data["num_comments"] / (data["score"] + 1)

# is_popular = score > average score
data["is_popular"] = data["score"] > avg_score


# -------- SAVE FILE -------- #

os.makedirs("data", exist_ok=True)

output_file = "data/trends_analysed.csv"

data.to_csv(output_file, index=False)

print("\nSaved to", output_file)