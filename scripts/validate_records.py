
import pandas as pd
import os

path = "data/landing"

for file in os.listdir(path):

    full_path = os.path.join(path, file)

    if file.endswith(".csv"):
        df = pd.read_csv(full_path)
    else:
        df = pd.read_json(full_path, lines=True)

    print(f"\nFile: {file}")
    print("Total records:", len(df))
    print("Duplicate records:", df.duplicated().sum())

    print("Missing values:")
    print(df.isnull().sum())
