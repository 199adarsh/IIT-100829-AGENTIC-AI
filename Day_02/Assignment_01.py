# Day 02 - Assignment 01: Fetch Posts from JSONPlaceholder API
# Fetches posts data using the requests module and saves it to posts.json.

import json
import os
import requests


def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts.json")

    try:
        # Send GET request to JSONPlaceholder API
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        # Parse JSON response into Python list of dictionaries
        posts = response.json()

        # Save formatted JSON to file
        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(posts, file, indent=2)

        print(f"Successfully fetched {len(posts)} posts.")
        print(f"Saved posts data to: {output_path}")
        if posts:
            print("Sample first post title:", posts[0]["title"])
    except requests.exceptions.RequestException as err:
        print("Error fetching posts:", err)


if __name__ == "__main__":
    main()
