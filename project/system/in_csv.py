import pandas as pd
import os

class TomCsv:
    @staticmethod
    def write_to_csv(new_data):
        os.makedirs("data", exist_ok=True)
        file_is=os.path.exists("data/data.csv")
        data = pd.DataFrame([new_data])
        data.to_csv('data/data.csv', index=False, header=not file_is, mode='a')

    @staticmethod
    def read_from_csv():
        if not os.path.exists("data/data.csv"):
            return pd.DataFrame(columns=['cost','category','time'])
        data = pd.read_csv('data/data.csv')
        return data
