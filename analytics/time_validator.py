import datetime
import logging
logging.basicConfig(
    filename = "log_energy.log",
    filemode = "a",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s -%(message)s"
)
def parse_and_inspect_date(date_str):
    try:
        upload_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return upload_date
    except ValueError:
        logging.warning(f"Invalid date: {date_str}")
        return None