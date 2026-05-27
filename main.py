from pymongo import MongoClient
import pandas as pd

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017")

db = client["schoolDB"]

collection = db["student_performance"]

# Read CSV
df = pd.read_csv("student_habits_performance.csv")

# Convert dataframe to dictionary
data = df.to_dict(orient="records")
collection.delete_many({})
# Insert into MongoDB
collection.insert_many(data)

print("CSV Data Inserted into MongoDB Successfully")
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["schoolDB"]

collection = db["student_performance"]

collection.create_index([
    ("student_id", 1),
    ("exam_score", 1)
])

print("Index Created Successfully")
from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://localhost:27017")

db = client["schoolDB"]

collection = db["student_performance"]

# Read data
data = list(collection.find({}, {"_id": 0}))

# DataFrame
df = pd.DataFrame(data)

print(df.head())
from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://localhost:27017")

db = client["schoolDB"]

collection = db["student_performance"]

data = list(collection.find({}, {"_id": 0}))

df = pd.DataFrame(data)

# Performance category
df["performance_category"] = pd.cut(
    df["exam_score"],
    bins=[0, 40, 60, 80, 100],
    labels=["Poor", "Average", "Good", "Excellent"]
)

print(df[
    ["student_id", "exam_score", "performance_category"]
].head())
df = df.sort_values(by="student_id")

df["score_diff"] = df["exam_score"].diff()

print(df[
    ["student_id", "exam_score", "score_diff"]
].head())
result = df.groupby("gender")["exam_score"].mean()

print(result)
BATCH_SIZE = 10000

skip = 0

while True:

    cursor = collection.find(
        {},
        {"_id": 0}
    ).skip(skip).limit(BATCH_SIZE)

    data = list(cursor)

    if not data:
        break

    df = pd.DataFrame(data)

    print(f"Processing batch {skip}")

    # analytics here

    skip += BATCH_SIZE
    processed_collection = db["processed_student_performance"]

processed_collection.delete_many({})

processed_data = df.to_dict(orient="records")

processed_collection.insert_many(processed_data)

print("Processed Data Stored Successfully")
