import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import math

titanic_data = pd.read_csv("titanic.csv")
titanic_data.head(10)

titanic_data.info()

titanic_data.describe()

titanic_data.isnull().sum()

sns.countplot(x='Survived', data=titanic_data)
plt.show()

sns.countplot(x='Survived', hue='Sex', data=titanic_data)
plt.show()

titanic_data['Age'].hist(bins=30)
plt.show()

titanic_data['Fare'].hist(bins=30)
plt.show()