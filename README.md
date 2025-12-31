IP Tracer - DevRashmal
======================

A simple Python GUI application to trace the location and details of any IP address 
using the ip-api.com API. Built with Tkinter for a hacker-style GUI.

Features
--------
- Trace any IPv4/IPv6 address.
- Retrieve details such as:
  - Country & country code
  - Region & city
  - ZIP code
  - Timezone
  - ISP and organization
  - ASN
  - Latitude & longitude
- Timestamp for trace results.
- Press Enter or click TRACE to run the search.
- Simple hacker-style GUI with green text on black background.
<img width="594" height="478" alt="fggfg" src="https://github.com/user-attachments/assets/ebfbc73b-76d6-4cba-b3ea-d06a0bc7040b" />

Installation
------------

Step 1: Install Python
1. Go to the official Python website: https://www.python.org/downloads/
2. Download the latest Python 3.x version for your OS (Windows/macOS/Linux).
3. During installation:
   - Check the box "Add Python to PATH".
   - Click "Install Now".
4. Verify installation:
   - Open Command Prompt/Terminal and run:
     python --version
   - You should see the Python version printed (e.g., Python 3.12.0).

Step 2: Install Required Libraries
1. Open Command Prompt/Terminal.
2. Install the requests library:
   pip install requests
> Note: Tkinter usually comes pre-installed with Python.

Step 3: Download IP Tracer
1. Clone the repository or download the ip_tracer.py file to your computer.

Step 4: Run the Application
1. Open Command Prompt/Terminal in the folder containing ip_tracer.py.
2. Run the script:
   python ip_tracer.py

Usage
-----
1. Open the application.
2. Enter the IP address you want to trace in the input box.
3. Press Enter or click the TRACE button.
4. The results will be displayed in the text area below the input box.

> Note: Make sure you have an active internet connection to fetch IP details from the API.

GUI Overview
------------
- Input Field: Enter IP address.
- TRACE Button: Initiates the trace.
- Result Box: Shows detailed IP information.
- Enter Key Support: You can press Enter instead of clicking the button.

License
-------
This project is open-source and free to use for educational purposes.
