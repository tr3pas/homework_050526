import pandas as pd

data = {
    'Product': ['Laptop', 'Smartphone', 'Tablet'],
    'Price': [1200, 800, 400],
    'Stock': [50, 150, 200]
}
df = pd.DataFrame(data)

first_data = {'Product': 'USB Hub', 'Price': 40, 'Stock': 150, 'Warranty': '2 years'}
first_df = pd.DataFrame([first_data])

second_data = {'Product': 'USB Hub', 'Price': 'Forty', 'Stock': 150}
second_df = pd.DataFrame([second_data])

df = pd.concat([df, first_df,second_df], ignore_index=True)




df_csv = pd.read_csv(
    filepath_or_buffer='homework.csv',
    sep=','
)


print(df_csv)

group_df = df_csv.groupby(['Region','Month'])

grouped_data = df_csv.groupby(['Region', 'Month'])['Rating'].mean()

agg_result = group_df.agg(
    Average_Rating_Score=("Rating", 'mean'),
).reset_index()

print(agg_result)