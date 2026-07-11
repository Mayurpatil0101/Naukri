Naukri Resume Auto Upload Automation

Automate the process of updating your resume on Naukri using Python and Selenium. This script logs into your Naukri account, navigates to your profile, uploads the latest resume, and helps keep your profile active in recruiter searches.

Features
Automated Naukri login
Automatic navigation to profile page
Resume upload functionality
Selenium WebDriver automation
Easy setup using uv
Suitable for scheduling with Windows Task Scheduler
Tech Stack
Python 3.12+
Selenium
Chrome WebDriver
uv (Python package manager)
Project Structure
naukri-resume-automation/
│
├── naukri_upload.py
├── .env
├── requirements.txt
├── README.md
└── resume/
    └── Mayur_Patil_ML.pdf
Prerequisites
Python 3.12 or later
Google Chrome installed
Naukri account
uv installed
Installation
Clone Repository
git clone https://github.com/yourusername/naukri-resume-automation.git
cd naukri-resume-automation
Create Virtual Environment
uv venv
Activate Environment

Windows:

.venv\Scripts\activate

Linux/Mac:

source .venv/bin/activate
Install Dependencies
uv add selenium python-dotenv
Environment Variables

Create a .env file in the project root.

NAUKRI_EMAIL=your_email@example.com
NAUKRI_PASSWORD=your_password
Configuration

Update the resume path in naukri_upload.py:

RESUME_PATH = r"C:\path\to\your\resume.pdf"
Running the Script
uv run naukri_upload.py
How It Works
Opens Naukri.com
Logs into your account
Navigates to your profile page
Uploads the latest resume
Updates profile visibility
Closes the browser
Scheduling Automation

You can schedule the script to run daily using Windows Task Scheduler.

Example

Program:

python

Arguments:

C:\Projects\naukri-resume-automation\naukri_upload.py
Security Notes
Never commit your .env file.
Add .env to .gitignore.
Use environment variables instead of hardcoded credentials.
Enable two-factor authentication on your Naukri account whenever possible.
Disclaimer

This project is intended for educational and personal automation purposes. Website structures may change over time, requiring updates to Selenium selectors. Users are responsible for complying with Naukri's Terms of Service.

Author

Mayur Patil

