import requests
import json
from datetime import datetime
from lib.generate_log import generate_log


def fetch_data():
    """Fetch a sample post from JSONPlaceholder API."""
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching data: {error}")
        return None


def save_data(data):
    """Save API data to a timestamped JSON file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"post_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Data successfully saved to {filename}")


def main():
    print("Starting Python Data Automation Tool...")

    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title"))
        save_data(post)

        log_entries = [
            "Application started",
            "Successfully fetched API data",
            "Successfully saved API data"
        ]

        generate_log(log_entries)

    else:
        generate_log(["Application started", "API data fetching failed"])

    print("Automation completed.")


if __name__ == "__main__":
    main()
