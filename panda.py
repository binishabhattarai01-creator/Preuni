import pandas as pd
df = pd.read_csv("data.csv")
#print(df)
#new_df = df.dropna()
#print(new_df)

df.fillna({"Calories": 130}, inplace=True)

