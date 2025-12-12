# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from pathlib import Path

from itemadapter import ItemAdapter

from slovenian_lottery_draws_scraper.items.base import BaseModel

import pandas
import sqlalchemy

#from slovenian_lottery_draws_scraper.items.loto import db_models as loto_db_models
#from slovenian_lottery_draws_scraper.items.eurojackpot import db_models as eurojackpot_db_models
#from slovenian_lottery_draws_scraper.items.vikinglotto import db_models as vikinglotto_db_models


class BaseItemsStoragePipeline:
    def __init__(self):
        self._stored_items = []

    @classmethod
    def from_crawler(cls, crawler):
        return cls()

    # Spider item processing callback methods.
    # =================================================
    def process_item(self, item, spider):
        self._stored_items.append(item)
        return item

    # Spider initialize and terminate callback methods.
    # =================================================
    def open_spider(self, spider):
        raise NotImplementedError()

    def close_spider(self, spider):
        raise NotImplementedError()

class BaseSqliteStoragePipeline:
    def __init__(self, db_filepath: str|Path,
                 item_class, model_class):
        self._db_engine = None
        self._db_session = None
        self._db_filepath = Path(db_filepath)
        self._item_class = item_class
        self._model_class = model_class

    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            db_filepath=crawler.settings.get("SQLITE_DB_PATH"),
        )

    # Spider item processing callback methods.
    # =================================================
    def process_item(self, item, spider):
        for item_class, model_class in item_model_mapping:
            if type(item) is item_class:
                if session.scalars(sqlalchemy.select(model_class).where(**ItemAdapter(item).asdict()).exists():
                    # Skip this item, is already in the database.
                    break
                # Insert the new item into the databse.
                self._db_session.add(mapping_model.from_item(item))
                break

        return item

    # Spider initialize and terminate callback methods.
    # =================================================
    def open_spider(self, spider):
        self._db_engine = sqlalchemy.create_engine(f"sqlite:///{self._db_filepath}")
        self._db_session = sqlalchemy.orm.Session(self._db_engine)
        BaseModel.metadata.create_all(
            self._db_engine,
            tables=[model.__table__ for item_class, model_class in self._item_model_mapping],
        )

    def close_spider(self, spider):
        self._db_session.commit()
        self._db_session.close()
        self._db_engine.dispose()
