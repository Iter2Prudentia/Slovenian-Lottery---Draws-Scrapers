# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html
import datetime
from typing import Optional
from dataclasses import (
    field,
    dataclass,
)


@dataclass
class LotoDrawItem:
    date_of_draw: Optional[datetime.date] = field(default=None)
    jackpot_won: Optional[bool] = field(default=None)
    number_1: Optional[int] = field(default=None)
    number_2: Optional[int] = field(default=None)
    number_3: Optional[int] = field(default=None)
    number_4: Optional[int] = field(default=None)
    number_5: Optional[int] = field(default=None)
    number_6: Optional[int] = field(default=None)
    extra_number: Optional[int] = field(default=None)

@dataclass
class LotoPlusDrawItem:
    date_of_draw: datetime.date = field(default=None)
    jackpot_won: bool = field(default=None)
    number_1: Optional[int] = field(default=None)
    number_2: Optional[int] = field(default=None)
    number_3: Optional[int] = field(default=None)
    number_4: Optional[int] = field(default=None)
    number_5: Optional[int] = field(default=None)
    number_6: Optional[int] = field(default=None)
    extra_number: Optional[int] = field(default=None)

@dataclass
class JokerSixDrawItem:
    date_of_draw: Optional[datetime.date] = field(default=None)
    jackpot_won: Optional[bool] = field(default=None)
    number_1: Optional[int] = field(default=None)
    number_2: Optional[int] = field(default=None)
    number_3: Optional[int] = field(default=None)
    number_4: Optional[int] = field(default=None)
    number_5: Optional[int] = field(default=None)
    number_6: Optional[int] = field(default=None)
