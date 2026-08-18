import pandas as pd

file_path = 'patients.csv'

def read_data(file_path):
    df = pd.read_csv(file_path)

    return df

print(read_data(file_path))