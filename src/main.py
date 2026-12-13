from pathlib import Path

import pandas as pd

from src.reporter import DataFrameReporter

DATA_PATH = Path(__file__).parent.parent / 'data' / 'payments.csv'


def main():
    data = pd.read_csv(DATA_PATH)
    reporter = DataFrameReporter()
    reporter.show_report(data, title='Отчёт по платежам')


if __name__ == '__main__':
    main()