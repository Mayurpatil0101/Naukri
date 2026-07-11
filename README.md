# Naukri Resume Auto Upload Automation

Automate your Naukri resume updates using Python and Selenium. This script logs into your Naukri account, navigates to your profile, and uploads the latest resume automatically.

## 🚀 Features

- Automated Naukri Login
- Resume Upload Automation
- Profile Update Support
- Selenium WebDriver Integration
- Environment Variable Support
- Easy Setup with `uv`

## 🛠️ Tech Stack

- Python 3.12+
- Selenium
- Chrome WebDriver
- uv
- python-dotenv

## 📂 Project Structure

```text
naukri-resume-automation/
│
├── naukri_upload.py
├── .env
├── .gitignore
├── README.md
└── resume/
    └── Mayur_Patil_ML.pdf
```

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/Mayurpatil0101/naukri-resume-automation.git

cd naukri-resume-automation
```

### Create Virtual Environment

```bash
uv venv
```

### Activate Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux/Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
uv add selenium python-dotenv
```

## 🔐 Environment Variables

Create a `.env` file:

```env
NAUKRI_EMAIL=your_email@example.com
NAUKRI_PASSWORD=your_password
```

## ⚙️ Configuration

Update the resume path inside `naukri_upload.py`:

```python
RESUME_PATH = r"C:\Users\Mayur\Documents\Mayur_Patil_ML.pdf"
```

## ▶️ Run the Script

```bash
uv run naukri_upload.py
```

## 📋 Workflow

1. Open Naukri.com
2. Login using credentials
3. Navigate to Profile Page
4. Upload Latest Resume
5. Save Changes
6. Close Browser

## 📅 Schedule Daily Execution

### Windows Task Scheduler

Program:

```text
python
```

Arguments:

```text
C:\Projects\naukri-resume-automation\naukri_upload.py
```

## 🔒 Security Best Practices

- Never commit `.env` files
- Add `.env` to `.gitignore`
- Use environment variables for credentials
- Enable Two-Factor Authentication on Naukri

## ⚠️ Disclaimer

This project is intended for educational and personal automation purposes only. Naukri may change its website structure, which can require updates to Selenium locators and automation logic.

## 👨‍💻 Author

**Mayur Patil**
