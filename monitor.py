import os
import time
import hashlib
import requests
from bs4 import BeautifulSoup
from twilio.rest import Client
from dotenv import load_dotenv
from datetime import datetime

# 1. Load Environment Variables
load_dotenv()

# Configuration
URL = os.getenv("TARGET_URL")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 1800))  # Default 30 mins
STATE_FILE = "last_state.txt"

# Twilio Config
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_WHATSAPP = os.getenv("FROM_WHATSAPP")
TO_WHATSAPP = os.getenv("TO_WHATSAPP")

def send_whatsapp_alert(message):
    """Sends a WhatsApp message using Twilio."""
    try:
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
        msg = client.messages.create(
            body=message,
            from_=FROM_WHATSAPP,
            to=TO_WHATSAPP
        )
        print(f"✅ Alert Sent! SID: {msg.sid}")
    except Exception as e:
        print(f"❌ Failed to send WhatsApp alert: {e}")

def get_page_hash():
    """Fetches the page, extracts the target section, and returns a SHA-256 hash."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(URL, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # TARGETED PARSING: Change this ID based on the website you are monitoring
        # Defaulting to a common container if specific ID isn't found
        content = soup.find('div', id='myTabContent') 
        
        if not content:
            print("⚠️ Target section not found. Falling back to body content.")
            content = soup.body

        # Clean text to remove dynamic whitespace issues
        clean_text = content.get_text(separator=' ', strip=True)
        
        # Generate SHA-256 Hash
        return hashlib.sha256(clean_text.encode('utf-8')).hexdigest()

    except requests.exceptions.RequestException as e:
        print(f"❌ Network Error: {e}")
        return None

def monitor():
    print(f"🎓 Academic Notice Monitor Started...")
    print(f"🎯 Target: {URL}")
    print(f"⏱️ Interval: {CHECK_INTERVAL} seconds")
    print("-" * 40)

    # Initial check to establish baseline
    if not os.path.exists(STATE_FILE):
        print("🆕 First run detected. Creating baseline...")
        current_hash = get_page_hash()
        if current_hash:
            with open(STATE_FILE, 'w') as f:
                f.write(current_hash)
            print("✅ Baseline set. Waiting for changes...")

    while True:
        try:
            print(f"🔍 Checking for updates at {datetime.now().strftime('%H:%M:%S')}...")
            
            new_hash = get_page_hash()
            
            if new_hash is None:
                print("⚠️ Skipping this check due to network error.")
                time.sleep(60) # Wait 1 min before retry
                continue

            # Read last known state
            with open(STATE_FILE, 'r') as f:
                last_hash = f.read().strip()

            # COMPARE
            if new_hash != last_hash:
                print("🚨 CHANGE DETECTED!")
                alert_msg = f"🔔 *New Academic Notice Detected!* \n\nCheck here: {URL}\n\n_System: Auto-Monitor_"
                
                send_whatsapp_alert(alert_msg)
                
                # Update state file
                with open(STATE_FILE, 'w') as f:
                    f.write(new_hash)
            else:
                print("✅ No changes found.")

            time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            print("\n🛑 Monitor stopped by user.")
            break
        except Exception as e:
            print(f"❌ Unexpected Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    monitor()