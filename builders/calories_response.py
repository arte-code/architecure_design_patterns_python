from factories.records import create_calories_log
from models.data import CaloriesResponse


class CaloriesResponseBuilder:
    """Stores the pieces of a CaloriesResponse as the handler learns them.

    It does not choose which logs fall inside the window; the handler does.
    """

    def __init__(self):
        self.period = None
        self.window_from = None
        self.to = None
        self.total_calories = 0
        self.count = 0
        self.logs = []

    def set_window(self, period, start, end):
        self.period = period
        self.window_from = start.strftime("%Y-%m-%dT%H:%M:%S")
        self.to = end.strftime("%Y-%m-%dT%H:%M:%S")

    def add_totals(self, total_calories, count):
        self.total_calories = total_calories
        self.count = count

    def add_logs(self, matched):
        self.logs = [create_calories_log(row, calories) for row, calories in matched]

    def get_result(self):
        return CaloriesResponse(
            period=self.period,
            window_from=self.window_from,
            to=self.to,
            total_calories=self.total_calories,
            count=self.count,
            logs=self.logs,
        )
