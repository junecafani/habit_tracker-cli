import json
from datetime import datetime, timedelta

# To store habit data
habit_data = "habit_data.json"

# Logic here
## Load data
def load_data():
    # data from habit_data / habit_data.json
    try: # Try: overcome errors by trial and error
        with open(habit_data, 'r') as file: # the object is open habit_data as read mode only
            return json.load(file) # back value json.load(file) if not error
    except FileNotFoundError:
        return {} #nothing
