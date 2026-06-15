import pandas as pd

df = pd.read_csv("../data/Titanic-Dataset.csv")

print("Original Shape:", df.shape)

df.drop_duplicates(inplace=True)

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df["Cabin"] = df["Cabin"].fillna("Unknown")

df["Survived"] = df["Survived"].astype("int")
df["Pclass"] = df["Pclass"].astype("int")

df.rename(
    columns={
        "PassengerId": "Passenger_ID",
        "Pclass": "Passenger_Class",
        "SibSp": "Siblings_Spouses",
        "Parch": "Parents_Children",
        "Fare": "Ticket_Fare"
    },
    inplace=True
)

print("Cleaned Shape:", df.shape)

df.to_csv("../data/cleaned_titanic.csv", index=False)

print("Dataset cleaned successfully.")