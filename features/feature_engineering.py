def build_features(data: dict) -> dict:
    return {
        "power_w": data["power_w"],
        "motion": int(data["motion"]),
        "door_recent": int(data["door_recent"]),
        "manual_override": int(data["manual_override"]),
        "sleep_window": int(data["sleep_window"]),
        "hour": int(data["hour"]),
        "temp_inside": float(data["temp_inside"]),
        "temp_outside": float(data["temp_outside"]),
        "likely_sleeping": int(data["sleep_window"] == 1),
    }
