import datetime

def current_time_tool(arguments=None):
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")