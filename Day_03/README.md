# Day 03 Assignments

## Questions

### Q1
Upload a CSV file. Input a SQL query from user and execute it on the CSV data (as dataframe). Display result on the page.

### Q2
Show Login Form. If login is successful (fake auth if username & passwd is same, consider valid user), show weather page. There input a city name from text box and display current weather information. Provide a logout button and on its click, display thanks message.

### Q3
For unauthenticated users, show menu (in sidebar) as Home, Login, Register. Keep login details in `users.csv`.
For authenticated users, show menu Explore CSV, See History, Logout.
Maintain CSV upload history (`userid`, `csv file name`, `date-time of upload`) into `userfiles.csv`.
Use `pandas` for reading/writing data CSVs.

## Solutions
- `Assignment_01.py` — Q1 (run with `streamlit run Assignment_01.py`)
- `Assignment_02.py` — Q2 (run with `streamlit run Assignment_02.py`, requires `OPENWEATHER_API_KEY` for live weather)
- `Assignment_03.py` — Q3 (run with `streamlit run Assignment_03.py`)
