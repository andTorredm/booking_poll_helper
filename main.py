from models.office import SitsManager
from utils.date_helper import DateHelper
from config.settings import EXCEL_PATH, WEEKDAY_TRANSLATIONS
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def display_availability(availability: dict) -> None:
    logging.info("Riepilogo posti per sondaggio:\n")
    for data in availability.values():
        rooms_str = " + ".join([f"{room.room_id} ({room.seats})" for room in data["rooms"]])
        print(
            f"{WEEKDAY_TRANSLATIONS[data['date'].strftime('%A')]} {data['date'].day}: "
            f"{rooms_str} [{data['total_seats']} posti]"
        )

def main():
    try:
        sits_manager = SitsManager(EXCEL_PATH)
        next_monday = DateHelper.get_next_monday()
        logging.info(f"Week starting: {DateHelper.format_date(next_monday)}\n")
        availability = sits_manager.get_week_availability(next_monday)
        display_availability(availability)
        
    except Exception as e:
        logging.error(f"Si è verificato un errore: {str(e)}")
        print(f"Errore: {str(e)}")

if __name__ == "__main__":
    main()
