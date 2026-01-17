from dataclasses import dataclass
from typing import Dict
import pandas as pd
import numpy as np
from config.settings import ROOMS_SITS

@dataclass
class RoomAvailability:
    room_id: str
    seats: int

class SitsManager:
    def __init__(self, excel_path: str):
        self.df = pd.read_excel(excel_path)
        self.rooms_sits = ROOMS_SITS

    def get_week_availability(self, start_date: pd.Timestamp) -> Dict:
        series = pd.to_datetime(self.df.iloc[:, 0]).dt.normalize()
        week_start_pos = self._find_week_start_position(series, start_date)
        return self._process_week_data(week_start_pos)

    def _find_week_start_position(self, series: pd.Series, start_date: pd.Timestamp) -> int:
        ge = np.where(series >= start_date)[0]
        if not ge.size:
            raise ValueError("Nessuna data >= oggi nel file")
        return ge[0]

    def _process_week_data(self, week_start_pos: int) -> Dict:
        max_row = len(self.df) - 1
        end_pos = min(week_start_pos + 4, max_row)
        
        if end_pos <= week_start_pos:
            raise ValueError("Non ci sono righe per la prossima settimana")
            
        return self._calculate_daily_availability(range(week_start_pos, end_pos + 1))

    def _calculate_daily_availability(self, date_range: range) -> Dict:
        rooms_columns = self.df.columns[3:-2]
        daily_availability = {}

        for day in date_range:
            day_data = self.df.iloc[day]
            booked_rooms = self._get_booked_rooms(day_data, rooms_columns)
            daily_availability[day] = self._format_daily_data(day_data, booked_rooms)

        return daily_availability

    def _get_booked_rooms(self, day_data: pd.Series, rooms_columns: pd.Index) -> pd.Series:
        return day_data[rooms_columns][day_data[rooms_columns].notnull()]

    def _format_daily_data(self, day_data: pd.Series, booked_rooms: pd.Series) -> Dict:
        rooms = [RoomAvailability("3.8", self.rooms_sits["3.8"])]
        
        if not booked_rooms.empty:
            rooms.extend([
                RoomAvailability(room, self.rooms_sits[room]) 
                for room in booked_rooms.index
            ])
            
        total_sits = sum(room.seats for room in rooms)
        
        return {
            "date": day_data.iloc[0],
            "rooms": rooms,
            "total_seats": total_sits
        }
