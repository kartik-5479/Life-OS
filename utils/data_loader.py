import pandas as pd


def load_data():
    df = pd.read_csv("screentime.csv")
    return df