import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\GlobaL\OneDrive\Desktop\New folder\Churn_Modelling.csv")

# Display first five rows
print(df.head())

# Check dataset dimensions
print(df.shape)

# Check column information
print(df.info())

# Check missing values
print(df.isnull().sum())

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\GlobaL\OneDrive\Desktop\New folder\Churn_Modelling.csv")

df.head()