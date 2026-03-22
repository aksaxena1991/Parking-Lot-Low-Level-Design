from datetime import datetime


class DateTimeParser:
    FORMAT = "%Y-%m-%d %H:%M:%S"

    @staticmethod
    def parse(date_str:str) -> datetime:
        try:
            return datetime.strptime(date_str, DateTimeParser.FORMAT)
        except ValueError as e:
            raise ValueError(f"Invalid date format: {date_str} expected as {DateTimeParser.FORMAT}") from e

    @staticmethod
    def format(dt:datetime) -> str:
        return dt.strftime(DateTimeParser.FORMAT)
