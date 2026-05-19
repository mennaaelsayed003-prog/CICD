import pandas as pd
data={
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'salary': [70000, 80000, 75000, 90000, 85000],

}
df=pd.DataFrame(data)
df ["salary_after_tax"]=df['salary']*0.9
df.to_csv("output.csv", index=False)
print("ETL process completed successfully. Data saved to output.csv")



