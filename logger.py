# logger.py

import json
from datetime import datetime

LOG_FILE = "route_log.jsonl"

def log_route(message, intent_data, response):

    log_entry = {
        "timestamp": str(datetime.now()),
        "message": message,
        "intent": intent_data["intent"],
        "confidence": intent_data["confidence"],
        "response": response
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(log_entry) + "\n")