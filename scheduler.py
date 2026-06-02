import pandas as pd
from datetime import datetime, timedelta


def to_minutes(time_str):
    t = datetime.strptime(time_str, "%H:%M")
    return t.hour * 60 + t.minute


def add_minutes(time_str, mins):
    t = datetime.strptime(time_str, "%H:%M")
    return (t + timedelta(minutes=mins)).strftime("%H:%M")


def run_scheduler(df):

    result = []

    station_available = {
        "B": 0
    }

    for _, row in df.iterrows():

        departure = row["departure"]

        if row["direction"] == "BK":

            charging_plan = "B,D"

            # Reach B
            arrival_b = add_minutes(departure, 220)

            arrival_b_min = to_minutes(arrival_b)

            # Handle midnight rollover
            if arrival_b_min < 300:
                arrival_b_min += 24 * 60

            charge_start_b = max(
                arrival_b_min,
                station_available["B"]
            )

            wait_b = charge_start_b - arrival_b_min

            charge_end_b = charge_start_b + 25

            station_available["B"] = charge_end_b

            leave_b = (
                datetime.strptime("00:00", "%H:%M")
                + timedelta(minutes=charge_end_b % (24 * 60))
            ).strftime("%H:%M")

            arrival_d = add_minutes(leave_b, 220)
            leave_d = add_minutes(arrival_d, 25)
            final_arrival = add_minutes(leave_d, 100)

            result.append({
                "bus_id": row["bus_id"],
                "operator": row["operator"],
                "direction": row["direction"],
                "departure": departure,
                "charging_plan": charging_plan,
                "arrival_B": arrival_b,
                "arrival_D": arrival_d,
                "wait_time": wait_b,
                "final_arrival": final_arrival
            })

        else:

            charging_plan = "D,B"

            arrival_d = add_minutes(departure, 100)
            leave_d = add_minutes(arrival_d, 25)

            arrival_b = add_minutes(leave_d, 220)

            arrival_b_min = to_minutes(arrival_b)

            if arrival_b_min < 300:
                arrival_b_min += 24 * 60

            charge_start_b = max(
                arrival_b_min,
                station_available["B"]
            )

            wait_b = charge_start_b - arrival_b_min

            charge_end_b = charge_start_b + 25

            station_available["B"] = charge_end_b

            leave_b = (
                datetime.strptime("00:00", "%H:%M")
                + timedelta(minutes=charge_end_b % (24 * 60))
            ).strftime("%H:%M")

            final_arrival = add_minutes(leave_b, 220)

            result.append({
                "bus_id": row["bus_id"],
                "operator": row["operator"],
                "direction": row["direction"],
                "departure": departure,
                "charging_plan": charging_plan,
                "arrival_B": arrival_b,
                "arrival_D": arrival_d,
                "wait_time": wait_b,
                "final_arrival": final_arrival
            })

    return pd.DataFrame(result)