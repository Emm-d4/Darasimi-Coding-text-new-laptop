import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\famil\Desktop\Darasimi-Coding-text-new-laptop\L224\IMDB Dataset.csv")

#display the first 5 rows of df
print("First 5 rows of data:")
print(df.head())
print()

# check the null value
print("Total null value in the value")
print(df.isnull().sum())
print()

# Define parameter bins_runtime for feature Runtime
print(df["Runtime"].unique())
print()

bins_time = np.arange(80, 230, 10)
plt.hist(df["Runtime"], edgecolor="black", bins=bins_time, color="g")
plt.ylabel("Count of movies")
plt.xlabel("Runtime")
plt.show()
