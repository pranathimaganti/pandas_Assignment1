import pandas as pd
import numpy as np
import json
import warnings
warnings.filterwarnings("ignore")


# ----------- Question 1-------
#1.Create a pandas DataFrame from the CSV and from Python lists/dicts.
df=pd.read_csv("sample.csv")
print("DataFrame loaded successfully from csv!")
print(df.head(), "\n")


# From Python dictionary
data_dict = {
    "store_id":[101, 102, 103],
    "store_name": ["Downtown", "Suburb", "Airport"],
    "date": ["2025-11-01", "2025-11-02", "2025-11-03"],
    "total":[2000, 3500, 1500]
}
# Here we are storing the values in a dictionary and then passing the dictionary to the DataFrame 
dict_df = pd.DataFrame(data_dict)
print("DataFrame created from python dictionary:")
print(dict_df, "\n")

# From Python lists
storeId = [201, 202, 203]
storeName = ["City Mall", "Hilltop", "Metro"]
dateList = ["2025-12-01", "2025-12-02", "2025-12-03"]
totalList= [2500, 1800, 3100]

# Here we are creating a dictionary from lists
list_df = pd.DataFrame({
    "store_id": storeId,
    "store_name": storeName,
    "date": dateList,
    "total": totalList
})
print("DataFrame created from Python lists:")
print(list_df, "\n")




# ------------ Question 2----------------------
"""2.Filter and subset rows/columns (e.g., sales for a store, date ranges, high-value transactions)."""

"""In df[df['store_id'] == 2], the condition store_id==2 returns True or False 
for each row. Pandas selects only rows where the condition is True. 
Similarly, the same logic applies for date ranges and high-value transactions."""
sales_store2=df[df['store_id']==2]
high_transactions = df[df['total']>5.00]
date_range= df[(df['date']>='2025-10-01') & (df['date']<='2025-10-03')]

print("store 2 sales:\n", sales_store2.head(),"\n")
print("transactions with high value are:\n", high_transactions.head(),"\n")
print("Sales between 2025-10-01 and 2025-10-03:\n", date_range.head(),"\n")



#------------Question 3----------
# 3.Compute descriptive statistics and group summaries (totals by store, average basket).

# Here, the .describe() method gives us the mean, median and the quartiles of the column Total in the dataset.
print("Summary statistics:")
print(df['total'].describe(), "\n")

# Total sales by store
# the groupby method enables us to group or collect the records having similar key values
sales_store = df.groupby('store_name')['total'].sum()
print("Total sales by store:\n", sales_store, "\n")

# Average basket(mean sales per transaction)
average_basket = df['total'].mean()
print("Average basket value is:", average_basket, "\n")





# ------------Question 4---------------
# 4.Perform simple cleaning (handle missing values, fix data types, drop duplicates).
# Handle missing values
# The fillna property helps us to fill the missing values and here, I have used mean to replace them and inplace=True replaces the records in the original file itself.
df['total'].fillna(df['total'].mean(), inplace=True)
df.dropna(subset=['store_id', 'date'], inplace=True)

# Fix data types
df['date'] = pd.to_datetime(df['date'])
df['store_id'] = df['store_id'].astype(int)

# Drop duplicates
df.drop_duplicates(inplace=True)

print("Data is cleaned successfully!")
print(df.info(), "\n")





# ------------Question 5---------------
# 5.Build a mini ETL pipeline: read CSV → clean & transform → output JSON.
def etl_pipeline(input_csv, output_json):
    data = pd.read_csv(input_csv)

    # Transform
    data['total'].fillna(data['total'].mean(), inplace=True)
    data.drop_duplicates(inplace=True)
    data['date']=pd.to_datetime(data['date'])
    summary = data.groupby('store_name')['total'].sum().reset_index()
    summary.rename(columns={'total':'total_sales'}, inplace=True)

    # Load data to JSON
    summary.to_json(output_json, orient='records', indent=4)
    print(f"ETL pipeline completed. JSON saved as {output_json}")

# The Input file is sample.csv and the output file is results.json
etl_pipeline("sample.csv", "results.json")





# ===================== 6. HANDS-ON TEST / ASSIGNMENT =====================

# Example extension idea: compute the profit and group the profit by store 

# Assume cost = 70% of total (just for demo)
df['cost'] = df['total'] * 0.7

# Profit = Sales-Cost
df['profit']=df['total']-df['cost']

# Group by store to see total profit per store
store_profit=df.groupby('store_name')['profit'].sum().reset_index()

print("\n\nExtended DataFrame with Profit:")
print(df[['transaction_id', 'store_name', 'total', 'cost', 'profit']].head(), "\n")

print("Total Profit by Store:")
print(store_profit, "\n")

# Save cleaned and extended data
df.to_csv("cleaned_sales.csv", index=False)
