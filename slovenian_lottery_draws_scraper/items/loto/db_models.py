from datetime import date

from sqlalchemy.orm import (
    mapped_column,
    Mapped,
)

from slovenian_lottery_draws_scraper.items.base import BaseModel
from slovenian_lottery_draws_scraper.items.loto import (
    LotoDrawItem,
    LotoPlusDrawItem,
    JokerSixDrawItem,
)


# Database models
# ===============
class LotoDrawModel(BaseModel):
    """
    Database table model for Loterija Slovenija - Loto results storage.
    """
    @staticmethod
    def from_item(item: LotoDrawItem) -> None:
        return LotoDrawModel(
            date_of_draw=item.date_of_draw,
            jackpot_won=item.jackpot_won,
            number_1=item.number_1,
            number_2=item.number_2,
            number_3=item.number_3,
            number_4=item.number_4,
            number_5=item.number_5,
            number_6=item.number_6,
            extra_number=item.extra_number,
        )

    __tablename__ = "slo_loto_draws"

    date_of_draw: Mapped[date] = mapped_column(primary_key=True)
    """When the draw happened."""
    jackpot_won: Mapped[bool]
    """Was any jackpot won at `date_of_draw`."""
    number_1: Mapped[int]
    """Lowest drawn number."""
    number_2: Mapped[int]
    """Second-lowest drawn number."""
    number_3: Mapped[int]
    """Third-lowest drawn number."""
    number_4: Mapped[int]
    """Third-highest drawn number."""
    number_5: Mapped[int]
    """Second-highest drawn number."""
    number_6: Mapped[int]
    """Biggest drawn number."""
    extra_number: Mapped[int]
    """Extra drawn number, always last."""

class LotoPlusDrawModel(BaseModel):
    """
    Database table model for Loterija Slovenija - Loto Plus results storage.
    """
    @staticmethod
    def from_item(item: LotoPlusDrawItem) -> None:
        return LotoPlusDrawModel(
            date_of_draw=item.date_of_draw,
            jackpot_won=item.jackpot_won,
            number_1=item.number_1,
            number_2=item.number_2,
            number_3=item.number_3,
            number_4=item.number_4,
            number_5=item.number_5,
            number_6=item.number_6,
            extra_number=item.extra_number,
        )

    __tablename__ = "slo_loto_plus_draws"

    date_of_draw: Mapped[date] = mapped_column(primary_key=True)
    """When the draw happened."""
    jackpot_won: Mapped[bool]
    """Was any jackpot won at `date_of_draw`."""
    number_1: Mapped[int]
    """Lowest drawn number."""
    number_2: Mapped[int]
    """Second-lowest drawn number."""
    number_3: Mapped[int]
    """Third-lowest drawn number."""
    number_4: Mapped[int]
    """Third-highest drawn number."""
    number_5: Mapped[int]
    """Second-highest drawn number."""
    number_6: Mapped[int]
    """Biggest drawn number."""
    extra_number: Mapped[int]
    """Extra drawn number, always last."""

class JokerSixDrawModel(BaseModel):
    """
    Database table model for Loterija Slovenija - Joker results storage.
    """
    @staticmethod
    def from_item(item: JokerSixDrawItem) -> None:
        return JokerSixDrawItem(
            date_of_draw=item.date_of_draw,
            jackpot_won=item.jackpot_won,
            number_1=item.number_1,
            number_2=item.number_2,
            number_3=item.number_3,
            number_4=item.number_4,
            number_5=item.number_5,
            number_6=item.number_6,
        )

    __tablename__ = "slo_loto_joker6_draws"

    date_of_draw: Mapped[date] = mapped_column(primary_key=True)
    """When the draw happened."""
    jackpot_won: Mapped[bool]
    """Was any jackpot won at `date_of_draw`."""
    number_1: Mapped[int]
    number_2: Mapped[int]
    number_3: Mapped[int]
    number_4: Mapped[int]
    number_5: Mapped[int]
    number_6: Mapped[int]
