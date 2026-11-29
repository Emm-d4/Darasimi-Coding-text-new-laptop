import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\famil\Desktop\Darasimi-Coding-text-new-laptop\L224\Bestsellers with categories.csv")

#display the first 5 rows of df
print("First 5 rows of data")
print(df.head())
print()

# check the null value 
print("Total null value in the data:")
print(df.isnull().sum())
print()

# Mean, Variance and Standard Deviation of User Rating (C)
mean_temp = np.mean(df["User Rating (C)"])
print(f"Mean User Rating is : {mean_temp}")
print()

var_temp = np.var(df["User Rating (C)"])
print(f"Variation of User Rating is : {var_temp}")
print()

standard_deviation_temp = np.std(df["User Rating (C)"])
print(f"Standard Deviation of User Rating is : {standard_deviation_temp}")
print()