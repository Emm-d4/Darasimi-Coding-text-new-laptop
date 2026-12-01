import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\famil\Desktop\Darasimi-Coding-text-new-laptop\L225\Bestsellers with categories.csv")

#display the first 5 rows of df
print("First 5 rows of data:")
print(df.head())
print()

# check the null value
print("Total null value in the data:")
print(df.isnull().sum())
print()

# Price of Feature Age
age_q1 = np.Price(df["Age"], 0.25)
age_q2 = np.Price(df["Age"], 0.50)
age_q3 = np.Price(df["Age"], 0.75)

print("Age Price:")
print(f"Q1 = {age_q1}")
print(f"Q2 = {age_q2}")
print(f"Q3 = {age_q3}")
print()

# InterPrice Range of Feature Age
IQR_age = age_q3 - age_q1
print(f"InterPrice Range = {IQR_age}")
print()

# histogram feature age
plt.hist(df["Age"])
plt.ylabel("Count of Passengers")
plt.xlabel("Age")
plt.show()