import urllib.parse
from enum import StrEnum
from collections.abc import Iterator
from datetime import (
    date,
    datetime,
)

import scrapy

from slovenian_lottery_draws_scraper.utils import parsers
from slovenian_lottery_draws_scraper.spiders.base import BaseDrawsSpider
from slovenian_lottery_draws_scraper.items.loto.loaders import DrawLoader
from slovenian_lottery_draws_scraper.items.loto import (
    LotoDrawItem,
    LotoPlusDrawItem,
    JokerSixDrawItem,
)


class LotoDrawsSpider(BaseDrawsSpider):
    name = "loto_draws"

    def __init__(self, scrape_newest_draw: str = "True", scrape_archive: str = "False",
                 scrape_specific_year: str|None = None, *args, **kwargs):
        super(LotoDrawsSpider, self).__init__(
            game_label="loto",
            draw_results_http_path="/loto/rezultati",
            draws_archive_id="loto",
            scrape_newest_draw=parsers.parse_as_boolean(scrape_newest_draw),
            scrape_archive=parsers.parse_as_boolean(scrape_archive),
            scrape_specific_year=None if scrape_specific_year == None else parsers.parse_as_integer(scrape_specific_year),
            *args, **kwargs,
        )

    def parse_newest_draw(self, response: scrapy.http.Response) -> Iterator[LotoDrawItem]:
        """
        Fetch the newest draw.
        """
        draw_results = response.css("section#main-content div.result")
        newest_draw_result = draw_results[0]

        item_loader = DrawLoader(LotoDrawItem(), newest_draw_result)
        item_loader.add_value("date_of_draw", response.css("section#main-content div#results-draw h2::text").get())
        item_loader.add_css("jackpot_won", "div.result div.text::text")
        item_loader.add_css("number_1", "div.number:nth-child(1)::text")
        item_loader.add_css("number_2", "div.number:nth-child(2)::text")
        item_loader.add_css("number_3", "div.number:nth-child(3)::text")
        item_loader.add_css("number_4", "div.number:nth-child(4)::text")
        item_loader.add_css("number_5", "div.number:nth-child(5)::text")
        item_loader.add_css("number_6", "div.number:nth-child(6)::text")
        item_loader.add_css("extra_number", "div.number:nth-child(7)::text")

        yield item_loader.load_item()

    def parse_draws_history(self, response: scrapy.http.Response) -> Iterator[LotoDrawItem]:
        """
        Parses all but the newest draw from all.
        """
        archived_draw_results_selection = response.css(f"#lotoGamesContent #{self.draws_archive_id} div.archive-element")

        for archived_draw_result in archived_draw_results_selection:
            item_loader = DrawLoader(LotoDrawItem(), archived_draw_result)
            item_loader.add_css("date_of_draw", "h3.date::text")
            item_loader.add_css("jackpot_won", "div.winnings span:nth-child(2)::text")
            item_loader.add_css("number_1", "div.number:nth-child(1)::text")
            item_loader.add_css("number_2", "div.number:nth-child(2)::text")
            item_loader.add_css("number_3", "div.number:nth-child(3)::text")
            item_loader.add_css("number_4", "div.number:nth-child(4)::text")
            item_loader.add_css("number_5", "div.number:nth-child(5)::text")
            item_loader.add_css("number_6", "div.number:nth-child(6)::text")
            item_loader.add_css("extra_number", "div.number:nth-child(7)::text")

            yield item_loader.load_item()

class LotoPlusDrawsSpider(BaseDrawsSpider):
    name = "loto_plus_draws"

    def __init__(self, scrape_newest_draw: str = "True", scrape_archive: str = "False",
                 scrape_specific_year: str|None = None, *args, **kwargs):
        super(LotoPlusDrawsSpider, self).__init__(
            game_label="lotoplus",
            draw_results_http_path="/loto/rezultati",
            draws_archive_id="lotoplus",
            scrape_newest_draw=parsers.parse_as_boolean(scrape_newest_draw),
            scrape_archive=parsers.parse_as_boolean(scrape_archive),
            scrape_specific_year=None if scrape_specific_year == None else parsers.parse_as_integer(scrape_specific_year),
            *args, **kwargs,
        )

    def parse_newest_draw(self, response: scrapy.http.Response) -> Iterator[LotoPlusDrawItem]:
        """
        Fetch the newest draw.
        """
        draw_results = response.css("section#main-content div.result")
        newest_draw_result = draw_results[1]

        item_loader = DrawLoader(LotoPlusDrawItem(), newest_draw_result)
        item_loader.add_value("date_of_draw", response.css("section#main-content div#results-draw h2::text").get())
        item_loader.add_css("jackpot_won", "div.result div.text::text")
        item_loader.add_css("number_1", "div.number:nth-child(1)::text")
        item_loader.add_css("number_2", "div.number:nth-child(2)::text")
        item_loader.add_css("number_3", "div.number:nth-child(3)::text")
        item_loader.add_css("number_4", "div.number:nth-child(4)::text")
        item_loader.add_css("number_5", "div.number:nth-child(5)::text")
        item_loader.add_css("number_6", "div.number:nth-child(6)::text")
        item_loader.add_css("extra_number", "div.number:nth-child(7)::text")

        yield item_loader.load_item()

    def parse_draws_history(self, response: scrapy.http.Response) -> Iterator[LotoPlusDrawItem]:
        """
        Parses all but the newest draw from all.
        """
        archived_draw_results_selection = response.css(f"#lotoGamesContent #{self.draws_archive_id} div.archive-element")

        for archived_draw_result in archived_draw_results_selection:
            item_loader = DrawLoader(LotoPlusDrawItem(), archived_draw_result)
            item_loader.add_css("date_of_draw", "h3.date::text")
            item_loader.add_css("jackpot_won", "div.winnings span:nth-child(2)::text")
            item_loader.add_css("number_1", "div.number:nth-child(1)::text")
            item_loader.add_css("number_2", "div.number:nth-child(2)::text")
            item_loader.add_css("number_3", "div.number:nth-child(3)::text")
            item_loader.add_css("number_4", "div.number:nth-child(4)::text")
            item_loader.add_css("number_5", "div.number:nth-child(5)::text")
            item_loader.add_css("number_6", "div.number:nth-child(6)::text")
            item_loader.add_css("extra_number", "div.number:nth-child(7)::text")

            yield item_loader.load_item()

class JokerSixDrawsSpider(BaseDrawsSpider):
    name = "loto_joker6_draws"

    def __init__(self, scrape_newest_draw: str = "True", scrape_archive: str = "False",
                 scrape_specific_year: str|None = None, *args, **kwargs):
        super(JokerSixDrawsSpider, self).__init__(
            game_label="joker",
            draw_results_http_path="/loto/rezultati",
            draws_archive_id="joker",
            scrape_newest_draw=parsers.parse_as_boolean(scrape_newest_draw),
            scrape_archive=parsers.parse_as_boolean(scrape_archive),
            scrape_specific_year=None if scrape_specific_year == None else parsers.parse_as_integer(scrape_specific_year),
            *args, **kwargs,
        )

    def parse_newest_draw(self, response: scrapy.http.Response) -> Iterator[JokerSixDrawItem]:
        """
        Fetch the newest draw.
        """
        draw_results = response.css("section#main-content div.result")
        newest_draw_result = draw_results[2]

        item_loader = DrawLoader(JokerSixDrawItem(), newest_draw_result)
        item_loader.add_value("date_of_draw", response.css("section#main-content div#results-draw h2::text").get())
        item_loader.add_css("jackpot_won", "div.result div.text::text")
        item_loader.add_css("number_1", "div.number:nth-child(1)::text")
        item_loader.add_css("number_2", "div.number:nth-child(2)::text")
        item_loader.add_css("number_3", "div.number:nth-child(3)::text")
        item_loader.add_css("number_4", "div.number:nth-child(4)::text")
        item_loader.add_css("number_5", "div.number:nth-child(5)::text")
        item_loader.add_css("number_6", "div.number:nth-child(6)::text")

        yield item_loader.load_item()

    def parse_draws_history(self, response: scrapy.http.Response) -> Iterator[JokerSixDrawItem]:
        """
        Parses all but the newest draw from all.
        """
        archived_draw_results_selection = response.css(f"#lotoGamesContent #{self.draws_archive_id} div.archive-element")

        for archived_draw_result in archived_draw_results_selection:
            item_loader = DrawLoader(JokerSixDrawItem(), archived_draw_result)
            item_loader.add_css("date_of_draw", "h3.date::text")
            item_loader.add_css("jackpot_won", "div.winnings span:nth-child(2)::text")
            item_loader.add_css("number_1", "div.number:nth-child(1)::text")
            item_loader.add_css("number_2", "div.number:nth-child(2)::text")
            item_loader.add_css("number_3", "div.number:nth-child(3)::text")
            item_loader.add_css("number_4", "div.number:nth-child(4)::text")
            item_loader.add_css("number_5", "div.number:nth-child(5)::text")
            item_loader.add_css("number_6", "div.number:nth-child(6)::text")

            yield item_loader.load_item()
