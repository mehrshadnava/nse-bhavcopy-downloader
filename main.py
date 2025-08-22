# ==============================================================================
# NSE Bhavcopy Downloader
#
# Author: Mehrshad Nava
# Version: 1.1
# Description: A simple and efficient script to download historical Bhavcopy
#              files from the National Stock Exchange (NSE) of India.
# ==============================================================================

import requests
import datetime as dt
import os
import time

# --- CONFIGURATION ---
# Set the date range for the download.
# Format: dt.date(YYYY, MM, DD)
START_DATE = dt.date(2025, 7, 15)
END_DATE   = dt.date(2025, 7, 22)

# Set the directory where you want to save the downloaded files.
# IMPORTANT: Replace "YOUR_DOWNLOAD_PATH_HERE" with your actual desired path.
# For example: "C:/Users/YourUser/Desktop/NSE_Data" or "/home/user/bhavcopies"
SAVE_DIR   = "YOUR_DOWNLOAD_PATH_HERE/nse_bhavcopy"

# --- SCRIPT SETTINGS (Advanced) ---
# Base URL for the NSE archives. The {date} part will be replaced automatically.
BASE_URL = "https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{date}_F_0000.csv.zip"

# Headers to mimic a real browser, helping to avoid connection errors.
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "application/zip",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
}

# Delay between each download request in seconds to be polite to the server.
POLITE_DELAY = 1.5 # seconds

def download_bhavcopy(target_date):
    """
    Downloads and saves the NSE Bhavcopy for a specific date.

    Args:
        target_date (datetime.date): The date for which to download the Bhavcopy.
    """
    # Format the date into the YYYYMMDD string required by the URL.
    date_str = target_date.strftime("%Y%m%d")
    url = BASE_URL.format(date=date_str)

    # Define the full path and filename for the output file.
    filename = os.path.join(SAVE_DIR, f"BhavCopy_{date_str}.csv.zip")

    print(f"-> Attempting to download for {target_date.strftime('%d-%b-%Y')}...")

    try:
        # Make the GET request to the NSE server.
        response = requests.get(url, headers=HEADERS, timeout=30)
        # Raise an exception for bad status codes (like 500, 503, etc.).
        response.raise_for_status()

        # If the request was successful (status code 200), save the file.
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"   [SUCCESS] Saved to {filename}")

    except requests.exceptions.HTTPError as http_err:
        # Handle specific HTTP errors, like 404 for missing files.
        if response.status_code == 404:
            print(f"   [INFO] No data found. It might be a weekend or a trading holiday.")
        else:
            print(f"   [ERROR] HTTP Error: {http_err} (Status code: {response.status_code})")

    except requests.exceptions.RequestException as req_err:
        # Handle other network-related errors (e.g., timeout, connection error).
        print(f"   [ERROR] A network error occurred: {req_err}")

    except Exception as e:
        # Catch any other unexpected errors.
        print(f"   [ERROR] An unexpected error occurred: {e}")

def main():
    """
    Main function to run the Bhavcopy download loop.
    """
    print("--- Starting NSE Bhavcopy Downloader ---")

    # Create the save directory if it doesn't already exist.
    try:
        os.makedirs(SAVE_DIR, exist_ok=True)
        print(f"Saving files to: {os.path.abspath(SAVE_DIR)}")
    except OSError as e:
        print(f"[CRITICAL] Could not create directory {SAVE_DIR}. Error: {e}")
        return # Exit if we can't create the directory

    # Loop through each day from the start date to the end date.
    current_date = START_DATE
    while current_date <= END_DATE:
        download_bhavcopy(current_date)
        # Move to the next day.
        current_date += dt.timedelta(days=1)
        # Wait for a moment before the next request.
        time.sleep(POLITE_DELAY)

    print("\n--- Download process finished. ---")

# This ensures the main() function is called only when the script is executed directly.
if __name__ == "__main__":
    main()
