import pandas as pd

data = pd.read_csv("sample_data.csv")
data = data.dropna()
data.to_csv("cleaned_data.csv", index=False)
print("Data cleaned and saved successfully.")
