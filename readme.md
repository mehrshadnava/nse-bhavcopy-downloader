NSE Bhavcopy Downloader
A simple, no-fuss Python script to download daily Bhavcopy files directly from the NSE India archives. Built for traders, analysts, and data nerds who need their data fix, fast.

🚀 How to Use
Follow these simple steps to get started.

1. Prerequisites
Make sure you have Python 3 installed on your system.

2. Clone the Repository
Open your terminal or command prompt and clone this repository to your local machine:

git clone https://github.com/mehrshadnava/nse-bhavcopy-downloader.git
cd nse-bhavcopy-downloader

3. Install Required Packages
Install the necessary Python libraries using the requirements.txt file. It's a good practice to do this in a virtual environment.

pip install -r requirements.txt

4. Configure the Script
Before you run the script, you must configure three variables inside the main Python file (main.py or the script's name):

START_DATE: Set the beginning of the date range you want to download.

END_DATE: Set the end of the date range.

SAVE_DIR: Most importantly, change "YOUR_DOWNLOAD_PATH_HERE/nse_bhavcopy" to the actual folder path on your computer where you want to save the files.

# --- CONFIGURATION ---
START_DATE = dt.date(2024, 1, 1)
END_DATE   = dt.date(2024, 1, 10)
SAVE_DIR   = "C:/Users/YourName/Desktop/NSE_Data/nse_bhavcopy" # Example for Windows
# SAVE_DIR   = "/home/user/data/nse_bhavcopy" # Example for Linux/Mac

5. Run the Downloader
Once configured, run the script from your terminal:

python your_script_name.py 

(Replace your_script_name.py with the actual name of the Python file)

The script will now start downloading the Bhavcopy files for each day in your specified date range, showing the progress in the terminal.

📝 Notes
Polite Delay: There is a 1.5-second delay between each download request to avoid overwhelming the NSE servers.

Holidays & Weekends: The script will automatically skip days where no data is available (e.g., trading holidays and weekends) and print an informational message.

URL Structure: This tool depends on the current URL structure of the NSE archives. If NSE changes it in the future, the script may need to be updated.