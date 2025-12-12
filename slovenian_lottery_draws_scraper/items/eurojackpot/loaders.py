import datetime
from typing import Sequence

from scrapy.loader import ItemLoader
from itemloaders.processors import (
    TakeFirst,
    MapCompose,
)

from slovenian_lottery_draws_scraper.utils import parsers


class DrawLoader(ItemLoader):
    default_input_processor = MapCompose(parsers.parse_as_integer)
    default_output_processor = TakeFirst()

    # Processing of field "date_of_draw".
    # ===================================
    date_of_draw_in = MapCompose(lambda value: value.removeprefix("Žrebanje ") if value.startswith("Žrebanje ") else value)
    def date_of_draw_out(self, values: Sequence[str]) -> datetime.date|None:
        if len(values) == 0:
            return None
        return parsers.parse_as_date(values[0])

    # Processing of field "jackpot_won".
    # ==================================
    jackpot_won_in = MapCompose(lambda value: "je bila izžrebana" in value or "je bil izžreban" in value)
    def jackpot_won_out(self, values: Sequence[str]) -> bool:
        if len(values) == 0:
            return False
        return parsers.parse_as_boolean(values[0])

    # Processing of the "number" fields.
    # ==================================
    number_1_in = MapCompose(parsers.parse_as_integer)
    number_1_out = TakeFirst()

    number_2_in = MapCompose(parsers.parse_as_integer)
    number_2_out = TakeFirst()

    number_3_in = MapCompose(parsers.parse_as_integer)
    number_3_out = TakeFirst()

    number_4_in = MapCompose(parsers.parse_as_integer)
    number_4_out = TakeFirst()

    number_5_in = MapCompose(parsers.parse_as_integer)
    number_5_out = TakeFirst()

    number_6_in = MapCompose(parsers.parse_as_integer)
    number_6_out = TakeFirst()

    euro_number_1_in = MapCompose(parsers.parse_as_integer)
    euro_number_1_out = TakeFirst()

    euro_number_2_in = MapCompose(parsers.parse_as_integer)
    euro_number_2_out = TakeFirst()
