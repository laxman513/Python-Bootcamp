import pandas as pd
from sklearn.preprocessing import LabelEncoder

data = {
    "City": ["Hyderabad", "Chennai", "Bangalore", "Hyderabad", "Chennai"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Create Label Encoder
encoder = LabelEncoder()

# Convert text into numbers
df["City_Encoded"] = encoder.fit_transform(df["City"])

print("\nDataset after Lable Enoding:")
print(df)

# Display Encoding Mapping
for city, number in zip(encoder.classes_, encoder.transform(encoder.classes_)):
    print(city, "=", number)
