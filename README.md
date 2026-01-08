# 🎓 Automated Academic Notice Monitor

> **Project Type:** Open Source Automation Utility
> **Author:** Aditya Kumar Gupta
> **Tech Domain:** Web Scraping • Automation • Notifications

A Python-based automation tool that continuously monitors university notice boards and sends **instant WhatsApp alerts** whenever a new academic notice is published.

The system uses **targeted DOM parsing** combined with **SHA-256 cryptographic hashing** to detect only meaningful changes while ignoring irrelevant webpage updates (like visitor counters or timestamps).

---

## 📌 Why This Project?
Students often miss critical academic updates due to:
* ❌ Lack of real-time alert systems.
* ❌ The hassle of manual and inconsistent checking.
* ❌ "False alarms" caused by dynamic webpage elements.

This tool automates the entire process with **accuracy**, **reliability**, and **security**.

---

## 🚀 Features
* ✅ **Targeted DOM Monitoring** – Tracks only the specific notice board section (`div` or `id`) to ensure relevance.
* ✅ **Smart Change Detection** – SHA-256 hashing creates a fingerprint of the content to prevent false alerts.
* ✅ **Instant WhatsApp Alerts** – Powered by the Twilio API.
* ✅ **Secure Credentials Handling** – Uses environment variables (`.env`) to protect API keys.
* ✅ **Fallback Monitoring** – Automatically monitors the full page if the target section is unavailable.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Web Scraping:** `Requests`, `BeautifulSoup4`
* **Change Detection:** SHA-256 Cryptographic Hashing
* **Messaging API:** Twilio (WhatsApp)
* **Security:** `python-dotenv`

---

## 📂 Project Structure
```text
academic-notice-monitor/
│
├── monitor.py          # Main automation script
├── requirements.txt    # Project dependencies
├── .env.example        # Template for API keys
├── .gitignore          # Git exclusion rules
└── README.md           # Documentation



----------⚙️ Installation & Setup----------

    1️⃣ Clone the Repository


git clone [https://github.com/AdityaGupta1911/academic-notice-monitor.git](https://github.com/AdityaGupta1911/academic-notice-monitor.git)
cd academic-notice-monitor

.................................................................................................................

    2️⃣ Create Virtual Environment (Recommended)


Windows:

python -m venv venv
venv\Scripts\activate


Linux / macOS:

python3 -m venv venv
source venv/bin/activate

.................................................................................................................

    3️⃣ Install Dependencies


pip install -r requirements.txt

.................................................................................................................

    4️⃣ Configure Environment Variables


Rename .env.example to .env.

Open .env and add your Twilio credentials:

Ini, TOML

TWILIO_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
FROM_WHATSAPP=whatsapp:+14155238886
TO_WHATSAPP=whatsapp:+91XXXXXXXXXX
TARGET_URL=[https://nsuniv.ac.in/archieve/](https://nsuniv.ac.in/archieve/)

⚠️ Security Note: The .env file is automatically excluded via .gitignore to prevent leaking your API keys.

.................................................................................................................

    ▶️ How to Run


Step 1: Join the Twilio Sandbox
If you are using a free Twilio account, you must activate the sandbox for your phone number.

Send the join code (e.g., join something-word) from your WhatsApp to the Twilio number.

Wait for the confirmation reply.

Step 2: Run the Script
Once configured, simply run the monitor:

python monitor.py
The script will now run in the background, checking for updates at the defined interval.

.................................................................................................................

    🧠 What Happens Internally ?
    

Fetch: The script downloads the HTML of the notice board.

Parse: It extracts only the relevant DOM section (e.g., #myTabContent).

Hash: A SHA-256 fingerprint is generated for that specific content.

Compare: It compares the new hash with the stored last_state.txt.

Alert: If the hashes differ, it triggers a WhatsApp message via Twilio and updates the local state.

.................................................................................................................

    🔧 Advanced: Monitoring a Different Website


By default, the script is optimized for Netaji Subhas University. To monitor a different site:

1. Update the URL Change TARGET_URL in your .env file to the new website.

2. Update the Target ID (Recommended) For best accuracy, find the specific HTML ID of the notice section on the new site:

Open the website and Right-click the notice section → Inspect.

Find the nearest div or section with an id="..." (e.g., <div id="news-container">).

                Update monitor.py:
                     
                    # Old
                        notice_board = soup.find("div", id="myTabContent")

                    # New
                        notice_board = soup.find("div", id="news-container")

Fallback Mode: If the ID is not found, the script automatically monitors the entire page body. This ensures reliability but may cause alerts for minor page changes.

.................................................................................................................

    📈 Use Cases


🎓 University & College Notice Boards

📅 Exam Schedules & Result Updates

💰 Scholarship Announcements

🏥 Admission & Counseling Updates

🔍 Tracking changes on static websites

|--------------------------------------------------------------|
|                       👨‍💻 Author                              |                   
|                                                              |
|     Aditya Kumar Gupta B.Tech Computer Science Engineering   |                           
|                                                              |
|--------------------------------------------------------------|



If you find this project useful, consider ⭐ starring the repository!