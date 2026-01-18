from datetime import datetime

def iso_to_milliseconds(iso_time):
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)

def unify_data(data):
    unified = []
    for item in data:
        timestamp = item["timestamp"]
        if isinstance(timestamp, str):
            timestamp = iso_to_milliseconds(timestamp)

        unified.append({
            "device_id": item["device_id"],
            "timestamp": timestamp,
            "temperature": item["temperature"],
            "humidity": item["humidity"]
        })
    return unified
