import os
import requests
from urllib.parse import urlparse

def main():
    print("🌍 Ubuntu Image Fetcher")
    print("Welcome to Ubuntu Image Fetcher")
    print("The best of the best image fetcher\n")

    # Prompt the user for an image URL
    url = input("Please enter the image URL: ").strip()

    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error if status code is not 200

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename in URL
            filename = "downloaded_image.jpg"

        # Path where the file will be saved
        filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Success! Image saved as: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Connection error: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()