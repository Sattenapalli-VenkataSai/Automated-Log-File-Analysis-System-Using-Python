import re
from datetime import datetime

INPUT_FILE = "../logs/raw_kaggle.log"
OUTPUT_FILE = "../logs/app.log"

pattern = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?\[(?P<time>.*?)\] "(?P<request>.*?)" (?P<status>\d+)'
)

with open(INPUT_FILE, "r") as infile, open(OUTPUT_FILE, "w") as outfile:
    for line in infile:
        match = pattern.search(line)
        if not match:
            continue

        ip = match.group("ip")
        raw_time = match.group("time").split()[0]
        request = match.group("request")
        status = int(match.group("status"))

        time_obj = datetime.strptime(raw_time, "%d/%b/%Y:%H:%M:%S")
        date = time_obj.strftime("%Y-%m-%d")
        time = time_obj.strftime("%H:%M:%S")

        if status >= 400:
            level = "ERROR"
        elif status >= 300:
            level = "WARNING"
        else:
            level = "INFO"

        outfile.write(f"{date} {time} {level} {ip} {request}\n")

print("Dataset converted successfully into app.log")
