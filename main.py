import pandas as pd

"""
Імпортуйте дані з файлу employees.csv у Pandas DataFrame.
Групуйте дані за стовпцем 'Department'.
Обчисліть середню зарплату для кожного департаменту.
Виведіть отримані результати.
"""


# df = pd.read_csv('task.csv')


# group_df = df.groupby('Department')


# agg_result = group_df.agg(
#     Avg_salary=('Salary', 'mean')
# )

# print(agg_result)


"""
1.Імпортуйте дані з файлу employee_performance.csv у Pandas DataFrame.
2.Групуйте дані за стовпцями 'Project' та 'Month'.
3.Обчисліть для кожної групи:
- Середній бал продуктивності ('Performance_Score').
- Максимальний бал продуктивності.
4.Перетворіть результати групування у звичайну таблицю.
5.Виведіть отриману агрегаційну таблицю.
"""

df = pd.read_csv(
    filepath_or_buffer='task2.csv',
    sep=','
)


print(df)

group_df = df.groupby(['Project','Month'])

agg_result = group_df.agg(
    Average_Performance_Score=("Performance_Score", 'mean'),
    Max_Performance_Score=("Performance_Score", 'max')
).reset_index()

print(agg_result)