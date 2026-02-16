import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def check_missing_values(df):
    print(df.isnull().sum())

def select_features(df):
    X = df.iloc[:, [3, 4]].values
    return X

if __name__ == "__main__":
    data = load_data("data/raw/Mall_Customers.csv")
    check_missing_values(data)