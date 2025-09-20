>>>Song Lyrics Scraper & Exporter

This project automates the process of searching for songs by lyrics on Chosic.com
 using Selenium WebDriver. It extracts song titles and lyric snippets, saves them into an Excel file, and stores the results in a SQL database for further analysis.

>>>Features

Automates browser interaction with Selenium.

Searches for songs by entering custom lyrics.

Scrapes song titles and lyric snippets from search results.

Saves extracted data into an Excel file (.xlsx).

Exports scraped results to a PostgreSQL database using Pandas.

>>>Tech Stack

Python

Selenium

Pandas

OpenPyXL

PostgreSQL

>>>How It Works

Launches Chrome with Selenium.

Navigates to Chosic’s “Find song by lyrics” page.

Inputs a keyword (e.g., "amplifier") into the search box.

Waits for results and scrapes song titles + lyrics snippets.

Writes data into an Excel file: song details.xlsx.

Reads the data into Pandas and inserts it into the database table song_details.