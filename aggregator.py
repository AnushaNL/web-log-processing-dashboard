def aggregate_logs(df):
    df['count'] = 1
    traffic_by_url = df.groupby('url')['count'].sum()
    status_codes = df.groupby('status')['count'].sum()
    return traffic_by_url, status_codes
