import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\famil\Desktop\Darasimi-Coding-text-new-laptop\L224\Weather Dataset.csv")

#display the first 5 rows of df
print("First 5 rows of data")
print(df.head())
print()

# check the null value 
print("Total null value in the data:")
print(df.isnull().sum())
print()

# Mean, Variance and Standard Deviation of Tempreture (C)
mean_temp = np.mean(df["Temperature (C)"])
print(f"Mean Temperature is : {mean_temp}")
print()

var_temp = np.var(df["Temperature (C)"])
print(f"Variation of Temperature is : {var_temp}")
print()

standard_deviation_temp = np.std(df["Temperature (C)"])
print(f"Standard Deviation of Temperature is : {standard_deviation_temp}")
print()