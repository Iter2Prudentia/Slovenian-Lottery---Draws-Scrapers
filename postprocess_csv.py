import argparse
from pathlib import Path

import pandas


# Parse arguments.
# ================
argument_parser = argparse.ArgumentParser()
argument_parser.add_argument(
    "csv_filepath",
    type=Path,
)
parsed_args = argument_parser.parse_args()

# Import and sort the dataset,
# then export the sorted one by
# overwriting the old csv file.
# =============================
dataset = pandas.read_csv(
    parsed_args.csv_filepath,
    index_col="date_of_draw",
    parse_dates=["date_of_draw"],
)
dataset.sort_index(
    inplace=True,
    ascending=False,
)
dataset.to_csv(parsed_args.csv_filepath)
