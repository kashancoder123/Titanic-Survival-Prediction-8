import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


data = pd.read_csv('Titanic Dataset.csv')

survival_counts = data["Survived"].value_counts()

plt.bar(["Died", "Survived"], survival_counts, color=["red", "green"])
plt.title("Titanic Survival Count")
plt.ylabel("Number of Passengers")
plt.show()

plt.pie(survival_counts, labels=["Died", "Survived"], autopct='%1.1f%%', colors=["red", "green"])
plt.title("Survival Percentage")
plt.show()