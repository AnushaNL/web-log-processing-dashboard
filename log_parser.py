import re

def parse_log_line(line):
    pattern = re.compile(
        r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?\[(?P<timestamp>.*?)\].*?(GET|POST)\s(?P<url>/\S*)?.*?(?P<status>\d{3})'
    )

    match = pattern.search(line)
    if match:
        return match.groupdict()
    return None
