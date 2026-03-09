#!/usr/bin/env bash

SPIDER_NAME="${1}"
OUTPUT_FILE="${SPIDER_NAME}.csv"

pipenv run scrapy crawl "${SPIDER_NAME}" \
-a scrape_archive=True \
-O "${OUTPUT_FILE}" \
&& pipenv run python3 postprocess_csv.py \
"${OUTPUT_FILE}"
