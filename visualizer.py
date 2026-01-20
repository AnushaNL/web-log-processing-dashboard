import matplotlib.pyplot as plt

def plot_traffic(traffic_by_url):
    traffic_by_url.plot(kind='bar')
    plt.title("Website Traffic by URL")
    plt.xlabel("URL")
    plt.ylabel("Number of Requests")
    plt.tight_layout()
    plt.show()

def plot_status_codes(status_codes):
    status_codes.plot(kind='pie', autopct='%1.1f%%')
    plt.title("HTTP Status Code Distribution")
    plt.show()
