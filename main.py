import pandas as pd
from log_parser import parse_log_line

def read_logs_in_chunks(file_path, chunk_size=5):
    data = []
    with open(file_path, 'r') as file:
        for line in file:
            parsed = parse_log_line(line)
            if parsed:
                data.append(parsed)
            if len(data) >= chunk_size:
                yield pd.DataFrame(data)
                data = []
        if data:
            yield pd.DataFrame(data)
from aggregator import aggregate_logs
from visualizer import plot_traffic, plot_status_codes

file_path = "logs/server_logs.txt"
final_df = []

for chunk in read_logs_in_chunks(file_path):
    final_df.append(chunk)

df = pd.concat(final_df)

traffic_by_url, status_codes = aggregate_logs(df)

plot_traffic(traffic_by_url)
plot_status_codes(status_codes)
