import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def show_head(df):
    print(df.head())

def show_info(df):
    print(df.info())

def pairplot(df):
    sns.pairplot(df)
    plt.show()