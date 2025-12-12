import urllib.parse
from enum import StrEnum
from typing import Type
from functools import cached_property
from datetime import (
    date,
    datetime,
)
from collections.abc import (
    Iterator,
    AsyncIterator,
)

import scrapy


class BaseDrawsSpider(scrapy.Spider):
    allowed_domains = ["www.loterija.si"]

    BASE_URL = "https://www.loterija.si"

    def __init__(self, game_label: str, draw_results_http_path: str,
                 draws_archive_id : str, scrape_newest_draw: bool = True,
                 scrape_archive: bool = False, scrape_specific_year: int|None = None,
                 *args, **kwargs):
        """
        TODO

        Parameters
        ----------
        game_label : str
            The label of the lottery game to scrape.
        draw_results_http_path : str
            Where the draw results are shown.
            Must not be absolute path!
        draws_archive_id : str
            Which section of the draw results archive
            to fetch.
        scrape_newest_draw : bool, default=True
            If set, will fetch the newest draw results.
        scrape_archive : bool, default=False
            If set, will fetch all archived draw results.
            To get the whole history both this and
            `scrape_newest_draw` need to be set!
        scrape_specific_year : int, None, default=None
            If set, fetches the all draw results from that year.
            Argumebnts `scrape_newest_draw` and
            `scrape_archive` are in that case ignored.
        """
        super(BaseDrawsSpider, self).__init__(*args, **kwargs)

        self.game_label = game_label
        self.draw_results_http_path = draw_results_http_path
        self.draws_archive_id = draws_archive_id
        self.scrape_newest_draw = scrape_newest_draw
        self.scrape_archive = scrape_archive
        self.scrape_specific_year = scrape_specific_year

    # Utility methods.
    # ================
    @cached_property
    def website_entry_url(self) -> str:
        """
        URL to the starting page of the website.

        Returns
        -------
        str
        """
        return urllib.parse.urljoin(
            base=BaseDrawsSpider.BASE_URL,
            url=self.draw_results_http_path,
        )

    def _build_ajax_draws_archive_url(self, year: int|None = None,
                                      page: int|None = None) -> str:
        """
        Construct the URL for calling the lotteries draws archive AJAX endpoint.

        Parameters
        ----------
        year : int, None, default=None
            From which year to fetch the archived draw results.
            If not set, will use the current year.
        page : int, default=1
            Pagination handling.
            By default goes to the first page.

        Returns
        -------
        str
            URL with absolute path.
        """
        # Construct the AJAX query parameters.
        # ====================================
        ajax_query_parameters = {
            "year": date.today().year if year == None else year,
            "selectedGame": self.game_label,
        }
        if page != None:
            ajax_query_parameters.update({"page": page})
        ajax_query_parameters.update({"ajax": ".archive-dynamic"})

        # Construct the AJAX request URL.
        # ===============================
        AJAX_QUERY_PARAMS = urllib.parse.urlencode(ajax_query_parameters)
        return f"{self.website_entry_url}?{AJAX_QUERY_PARAMS}"

    def _get_archived_years(self, response: scrapy.http.Response) -> list[int]:
        """
        Get all suported years from the queried draws archive AJAX endpoint.

        Parameters
        ----------
        response
            A scrapy response from one of its performed requests.

        Returns
        -------
        list[int]

        Notes
        -----
        Depending on the URL query parameter ``selectedGame``,
        the scraped data will be tied to that lottery game.
        """
        draw_years_list_string = response.css("div.archive-row-data::attr(data-draw_years)").get()
        sanitized_draw_years_list = draw_years_list_string.strip("[]").split(",")
        return list(map(int, sanitized_draw_years_list))

    # Scraping logic.
    # ===============
    async def start(self) -> AsyncIterator[scrapy.http.Response]:
        if self.scrape_specific_year == None:
            if self.scrape_newest_draw:
                yield scrapy.Request(
                    url=self.website_entry_url,
                    callback=self.parse_newest_draw,
                )

            if self.scrape_archive:
                AJAX_URL = self._build_ajax_draws_archive_url()
                yield scrapy.Request(
                    url=AJAX_URL,
                    callback=self.redirect_to_each_year_of_archived_draws,
                    dont_filter=True,
                )
        else:
            if self.scrape_specific_year == date.today().year:
                yield scrapy.Request(
                    url=self.website_entry_url,
                    callback=self.parse_newest_draw,
                )
            AJAX_URL = self._build_ajax_draws_archive_url(
                year=self.scrape_specific_year,
            )
            yield scrapy.Request(
                url=AJAX_URL,
                callback=self.redirect_to_pages,
                cb_kwargs={"from_archived_year": self.scrape_specific_year}
            )

    def redirect_to_each_year_of_archived_draws(self, response: scrapy.http.Response) -> Iterator[scrapy.http.Response]:
        """
        Based on the requested lottery game, the response will
        contain a list of years with archived draw results, which
        it will iterate through to capture its archived history.

        Parameters
        ----------
        response : scrapy.http.Response
        """
        ARCHIVED_YEARS_LIST = self._get_archived_years(response)
        self.logger.debug(f"{ARCHIVED_YEARS_LIST=}")
        for archived_year in ARCHIVED_YEARS_LIST:
            AJAX_URL = self._build_ajax_draws_archive_url(
                year=archived_year,
            )
            yield scrapy.Request(
                url=AJAX_URL,
                callback=self.redirect_to_pages,
                cb_kwargs={"from_archived_year": archived_year}
            )

    def redirect_to_pages(self, response: scrapy.http.Response,
                          from_archived_year: int|None = None) -> Iterator[scrapy.http.Response]:
        """
        Handles pagination in the draws archive AJAX endpoint.
        """
        pages = [
            self._build_ajax_draws_archive_url(
                year=from_archived_year,
                page=1,
            )
        ]

        for page_http_path in response.css("a.pagination-page::attr(href)").getall():
            pages.append(f"https://www.loterija.si{page_http_path}&ajax=.archive-dynamic")

        self.logger.debug(f"Should redirect to pages {pages}")
        for page_url in pages:
            yield scrapy.Request(
                url=page_url,
                callback=self.parse_draws_history,
            )

    def parse_newest_draw(self, response) -> Iterator[scrapy.Item]:
        raise NotImplementedError("Needs to be implemented by the inheriting class!")

    def parse_draws_history(self, response) -> Iterator[scrapy.Item]:
        raise NotImplementedError("Needs to be implemented by the inheriting class!")

