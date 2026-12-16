from dataclasses import asdict, dataclass

from models.enums import ActivityLevel, Gender, Period

Number = int | float


# Requests: what a route reads.


@dataclass
class LogRequest:
    type: str
    minutes: Number


@dataclass
class ActivityRequest:
    name: str
    calories_per_60_min: Number


@dataclass
class PeriodRequest:
    period: Period


@dataclass
class UserRequest:
    age: Number
    gender: Gender
    weight_kg: Number
    height_cm: Number
    goal: str


# File records: one row of a JSON file.


@dataclass
class ActivityRecord:
    name: str
    calories_per_60_min: Number


@dataclass
class LogRow:
    type: str
    minutes: Number
    logged_at: str


@dataclass
class ActivityLogged:
    event: str
    type: str
    minutes: Number
    calories: int
    at: str


@dataclass
class WeeklyGoalReached:
    event: str
    calories: int
    goal: int
    at: str


@dataclass
class UserRecord:
    age: Number
    gender: Gender
    weight_kg: Number
    height_cm: Number
    goal: str


# Responses: what a route returns.


@dataclass
class LogResponse:
    type: str
    minutes: Number
    calories: int
    logged_at: str
    weekly_calories: int
    weekly_goal: int
    goal_reached: bool


@dataclass
class ActivityResponse:
    name: str
    calories_per_60_min: Number


@dataclass
class CaloriesLog:
    type: str
    minutes: Number
    logged_at: str
    calories: int


@dataclass
class CaloriesResponse:
    period: Period
    window_from: str
    to: str
    total_calories: int
    count: int
    logs: list[CaloriesLog]

    def to_dict(self):
        data = asdict(self)
        data["from"] = data.pop("window_from")
        return data


@dataclass
class UserProfileResponse:
    age: Number
    gender: Gender
    weight_kg: Number
    height_cm: Number
    goal: str


@dataclass
class TargetsResponse:
    period: Period
    calories_burned: int
    weekly_calories: int
    activity_level: ActivityLevel
    activity: str
    daily_targets: dict | None
    bmr: Number | None
    tdee: Number | None


@dataclass
class RequestStatsResponse:
    count: int
    last_path: str | None
    last_seconds: float | None


@dataclass
class ErrorResponse:
    error: str


# Outgoing query to the macros API. Plain str, not Gender: urlencode would
# send a str enum as "Gender.MALE".


@dataclass
class MacrosQuery:
    age: Number
    gender: str
    weight_kg: Number
    height_cm: Number
    activity: str
    goal: str
