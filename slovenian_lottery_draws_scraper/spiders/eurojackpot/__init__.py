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
from slovenian_lottery_draws_scraper.items.eurojackpot.loaders import DrawLoader
from slovenian_lottery_draws_scraper.items.eurojackpot import (
    EurojackpotDrawItem,
    JokerSixDrawItem,
)


class EurojackpotDrawsSpider(BaseDrawsSpider):
    name = "eurojackpot_draws"

    def __init__(self, scrape_newest_draw: str = "True", scrape_archive: str = "False",
                 scrape_specific_year: str|None = None, *args, **kwargs):
        super(EurojackpotDrawsSpider, self).__init__(
            game_label="eurojackpot",
            draw_results_http_path="/eurojackpot/rezultati",
            draws_archive_id="ejp",
            scrape_newest_draw=parsers.parse_as_boolean(scrape_newest_draw),
            scrape_archive=parsers.parse_as_boolean(scrape_archive),
            scrape_specific_year=None if scrape_specific_year == None else parsers.parse_as_integer(scrape_specific_year),
            *args, **kwargs,
        )

    def parse_newest_draw(self, response: scrapy.http.Response) -> Iterator[EurojackpotDrawItem]:
        """
        Fetch the newest draw.
        """
        draw_results = response.css("section#main-content div.result")
        newest_draw_result = draw_results[0]

        item_loader = DrawLoader(EurojackpotDrawItem(), newest_draw_result)
        item_loader.add_value("date_of_draw", response.css("section#main-content div#results-draw h2::text").get())
        item_loader.add_css("jackpot_won", "div.result div.text::text")
        item_loader.add_css("number_1", "div.number:nth-child(1)::text")
        item_loader.add_css("number_2", "div.number:nth-child(2)::text")
        item_loader.add_css("number_3", "div.number:nth-child(3)::text")
        item_loader.add_css("number_4", "div.number:nth-child(4)::text")
        item_loader.add_css("number_5", "div.number:nth-child(5)::text")
        item_loader.add_css("euro_number_1", "div.number:nth-child(6)::text")
        item_loader.add_css("euro_number_2", "div.number:nth-child(7)::text")

        yield item_loader.load_item()

    def parse_draws_history(self, response: scrapy.http.Response) -> Iterator[EurojackpotDrawItem]:
        """
        Parses all but the newest draw from all.
        """
        archived_draw_results_selection = response.css(f"#ejpGamesContent #{self.draws_archive_id} div.archive-element")

        for archived_draw_result in archived_draw_results_selection:
            item_loader = DrawLoader(EurojackpotDrawItem(), archived_draw_result)
            item_loader.add_css("date_of_draw", "h3.date::text")
            item_loader.add_css("jackpot_won", "div.winnings span:nth-child(2)::text")
            item_loader.add_css("number_1", "div.number:nth-child(1)::text")
            item_loader.add_css("number_2", "div.number:nth-child(2)::text")
            item_loader.add_css("number_3", "div.number:nth-child(3)::text")
            item_loader.add_css("number_4", "div.number:nth-child(4)::text")
            item_loader.add_css("number_5", "div.number:nth-child(5)::text")
            item_loader.add_css("euro_number_1", "div.number:nth-child(6)::text")
            item_loader.add_css("euro_number_2", "div.number:nth-child(7)::text")

            yield item_loader.load_item()

class JokerSixDrawsSpider(BaseDrawsSpider):
    name = "eurojackpot_joker6_draws"

    def __init__(self, scrape_newest_draw: str = "True", scrape_archive: str = "False",
                 scrape_specific_year: str|None = None, *args, **kwargs):
        super(JokerSixDrawsSpider, self).__init__(
            game_label="joker",
            draw_results_http_path="/eurojackpot/rezultati",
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
        newest_draw_result = draw_results[1]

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
        archived_draw_results_selection = response.css(f"#ejpGamesContent #{self.draws_archive_id} div.archive-element")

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
