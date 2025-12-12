from datetime import date

from sqlalchemy.orm import (
    mapped_column,
    Mapped,
)

from slovenian_lottery_draws_scraper.items.base import BaseModel
from slovenian_lottery_draws_scraper.items.eurojackpot import (
    EurojackpotDrawItem,
    JokerSixDrawItem,
)


# Database models
# ===============
class EurojackpotDrawModel(BaseModel):
    """
    Database table model for Loterija Slovenija - Eurojackpot results storage.
    """
    @staticmethod
    def from_item(item: EurojackpotDrawItem) -> None:
        return EurojackpotDrawModel(
            date_of_draw=item.date_of_draw,
            jackpot_won=item.jackpot_won,
            number_1=item.number_1,
            number_2=item.number_2,
            number_3=item.number_3,
            number_4=item.number_4,
            number_5=item.number_5,
            euro_number_1=item.euro_number_1,
            euro_number_2=item.euro_number_2,
        )

    __tablename__ = "eurojackpot_draws"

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
    """Second-highest drawn number."""
    number_5: Mapped[int]
    """Highest drawn number."""
    euro_number_1: Mapped[int]
    """Lowest value extra number, drawn from a separate drum."""
    euro_number_2: Mapped[int]
    """Highest value extra number, drawn from a separate drum."""

class JokerSixDrawModel(BaseModel):
    """
    Database table model for Loterija Slovenija - Eurojackpot+Joker results storage.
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

    __tablename__ = "eurojackpot_joker6_draws"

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
