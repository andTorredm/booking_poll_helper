from datetime import datetime
import pandas as pd
from typing import Union

class DateHelper:
    @staticmethod
    def get_next_monday() -> pd.Timestamp:
        today = pd.Timestamp.now().normalize()
        days_to_next_monday = 7 - today.weekday()
        return today + pd.Timedelta(days=days_to_next_monday)

    @staticmethod
    def format_date(date: Union[pd.Timestamp, datetime]) -> str:
        return date.strftime("%A %d %B %Y")
