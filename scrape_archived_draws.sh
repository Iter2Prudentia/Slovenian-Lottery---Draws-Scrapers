#!/usr/bin/env bash

OUTPUT_FILE='archived_draws.csv'
SPIDER_NAME="${1}"


pipenv run scrapy crawl "${SPIDER_NAME}" \
-a scrape_archive=True \
-O "${OUTPUT_FILE}" \
&& pipenv run python3 postprocess_csv.py \
"${OUTPUT_FILE}"
