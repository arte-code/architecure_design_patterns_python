from models.const import CAL_PER_HOUR
from models.data import (
    ActivityLogged,
    ActivityRecord,
    ActivityRequest,
    ActivityResponse,
    CaloriesLog,
    ErrorResponse,
    LogRequest,
    LogResponse,
    LogRow,
    MacrosQuery,
    PeriodRequest,
    RequestStatsResponse,
    TargetsResponse,
    UserProfileResponse,
    UserRecord,
    UserRequest,
    WeeklyGoalReached,
)
from models.enums import Gender, Period

WEEKLY_GOAL = 500


def burned_calories(calories_per_60_min, minutes):
    return int(round(calories_per_60_min * float(minutes) / 60))


# Requests


def create_log_request(activity_type, minutes):
    return LogRequest(type=activity_type, minutes=minutes)


def create_activity_request(name, calories_per_60_min):
    return ActivityRequest(name=name, calories_per_60_min=calories_per_60_min)


def create_period_request(period):
    return PeriodRequest(period=Period(period))


def create_user_request(age, gender, weight_kg, height_cm, goal):
    return UserRequest(
        age=age,
        gender=Gender(gender),
        weight_kg=weight_kg,
        height_cm=height_cm,
        goal=goal,
    )


# File records


def create_log_row(activity_type, minutes, logged_at):
    return LogRow(
        type=activity_type,
        minutes=minutes,
        logged_at=logged_at,
    )


def create_log_records(rows):
    return [create_log_row(r["type"], r["minutes"], r["logged_at"]) for r in rows]


def create_activity_record(name, calories_per_60_min):
    return ActivityRecord(name=name, calories_per_60_min=calories_per_60_min)


def create_activity_records(rows):
    return [create_activity_record(r["name"], r[CAL_PER_HOUR]) for r in rows]


def create_activity_logged(row, calories):
    return ActivityLogged(
        event="activity_logged",
        type=row.type,
        minutes=row.minutes,
        calories=calories,
        at=row.logged_at,
    )


def create_weekly_goal_reached(calories, at):
    return WeeklyGoalReached(
        event="weekly_goal_reached",
        calories=calories,
        goal=WEEKLY_GOAL,
        at=at,
    )


def create_notice_records(rows):
    notices = []
    for r in rows:
        if r["event"] == "weekly_goal_reached":
            # Keep the stored goal; create_weekly_goal_reached would reset it.
            notices.append(
                WeeklyGoalReached(
                    event=r["event"], calories=r["calories"], goal=r["goal"], at=r["at"]
                )
            )
        else:
            notices.append(
                ActivityLogged(
                    event=r["event"],
                    type=r["type"],
                    minutes=r["minutes"],
                    calories=r["calories"],
                    at=r["at"],
                )
            )
    return notices


def create_user_records(row):
    return [
        UserRecord(
            age=row["age"],
            gender=Gender(row["gender"]),
            weight_kg=row["weight_kg"],
            height_cm=row["height_cm"],
            goal=row["goal"],
        )
    ]


# Responses


def create_log_response(row, calories, weekly_calories):
    return LogResponse(
        type=row.type,
        minutes=row.minutes,
        calories=calories,
        logged_at=row.logged_at,
        weekly_calories=weekly_calories,
        weekly_goal=WEEKLY_GOAL,
        goal_reached=weekly_calories >= WEEKLY_GOAL,
    )


def create_activity_response(record):
    return ActivityResponse(
        name=record.name, calories_per_60_min=record.calories_per_60_min
    )


def create_calories_log(row, calories):
    return CaloriesLog(
        type=row.type,
        minutes=row.minutes,
        logged_at=row.logged_at,
        calories=calories,
    )


def create_user_profile_response(incoming):
    return UserProfileResponse(
        age=incoming.age,
        gender=incoming.gender,
        weight_kg=incoming.weight_kg,
        height_cm=incoming.height_cm,
        goal=incoming.goal,
    )


def create_targets_response(
    period, calories_burned, weekly_calories, level, activity, payload
):
    return TargetsResponse(
        period=period,
        calories_burned=calories_burned,
        weekly_calories=weekly_calories,
        activity_level=level,
        activity=activity,
        daily_targets=payload.get("daily_targets"),
        bmr=payload.get("bmr"),
        tdee=payload.get("tdee"),
    )


def create_request_stats_response(requests):
    return RequestStatsResponse(
        count=requests.count,
        last_path=requests.last_path,
        last_seconds=requests.last_seconds,
    )


def create_error(message):
    return ErrorResponse(error=message)


def create_macros_query(user, activity):
    return MacrosQuery(
        age=user.age,
        gender=user.gender.value,
        weight_kg=user.weight_kg,
        height_cm=user.height_cm,
        activity=activity,
        goal=user.goal,
    )
