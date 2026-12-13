from pathlib import Path

import pandas as pd


class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all

    def show_report(self, df, title=None):
        if title is not None:
            print(title)

        columns_count = df.shape[1]
        rows_count = df.shape[0]
        duplicates_count = df.duplicated().sum()
        duplicates_share = duplicates_count / rows_count

        print(f'Количество столбцов: {columns_count}')
        print(f'Количество строк: {rows_count}')
        print(f'Количество дубликатов: {duplicates_count}')
        print(f'Доля дубликатов: {format(duplicates_share, self.percent_format)}')


reporter = DataFrameReporter()

DATA_PATH = Path(__file__).parent.parent / 'data' / 'payments.csv'
data = pd.read_csv(DATA_PATH)

reporter.show_report(data)