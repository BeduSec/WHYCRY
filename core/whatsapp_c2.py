#!/usr/bin/env python3
# Enhanced WhatsApp C2 Controller v5.0
# BeduSec Tactical Operations

import asyncio
import aiohttp
import json
import os
import time
import base64
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
import undetected_chromedriver as uc
import pickle
import tempfile

class EnhancedWhatsAppC2:
    """Advanced WhatsApp Web Control with Anti-Detection"""
    
    def __init__(self, session_path=None):
        self.driver = None
        self.session_path = session_path or f"{tempfile.gettempdir()}/whycry_session"
        self.qr_code_path = f"{self.session_path}/qr.png"
        self.authenticated = False
        self.message_queue = asyncio.Queue()
        self.contacts = {}
        self.logger = logging.getLogger("WHYCRY-WhatsApp")
        
        os.makedirs(self.session_path, exist_ok=True)
        
    def create_stealth_driver(self):
        """Create undetectable Chrome instance"""
        options = uc.ChromeOptions()
        
        # Anti-detection arguments
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument(f"--user-data-dir={self.session_path}/chrome_data")
        
        # Mobile emulation
        options.add_experimental_option("mobileEmulation", {
            "deviceName": "iPhone 12 Pro"
        })
        
        # Remove automation flags
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Set preferences
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2,
            "excludeSwitches": ["enable-automation"]
        }
        options.add_experimental_option("prefs", prefs)
        
        try:
            self.driver = uc.Chrome(
                options=options,
                version_main=120,
                driver_executable_path="/data/data/com.termux/files/usr/bin/chromedriver"
            )
            
            # Execute stealth scripts
            stealth_js = """
            // Override webdriver property
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
            
            // Override permissions
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
            
            // Spoof plugins
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5]
            });
            
            // Spoof languages
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en']
            });
            
            console.log('WHYCRY Stealth Mode: ACTIVE');
            """
            
            self.driver.execute_script(stealth_js)
            
        except Exception as e:
            self.logger.error(f"Driver creation failed: {e}")
            # Fallback to regular Chrome
            options = Options()
            options.add_argument("--headless=new")
            self.driver = webdriver.Chrome(options=options)
        
        return self.driver
    
    async def authenticate(self):
        """QR Code authentication with persistence"""
        if os.path.exists(f"{self.session_path}/session.pkl"):
            self.driver.get("https://web.whatsapp.com")
            # Load saved session
            with open(f"{self.session_path}/session.pkl", "rb") as f:
                cookies = pickle.load(f)
                for cookie in cookies:
                    self.driver.add_cookie(cookie)
            self.driver.refresh()
            
            # Check if still logged in
            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"]'))
                )
                self.authenticated = True
                self.logger.info("Session restored successfully")
                return True
            except:
                self.logger.warning("Session expired, re-authenticating")
        
        # New authentication
        self.driver.get("https://web.whatsapp.com")
        
        # Wait for QR and capture
        try:
            qr_element = WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located((By.XPATH, '//canvas[@aria-label="Scan me!"]'))
            )
            
            # Save QR code
            qr_element.screenshot(self.qr_code_path)
            self.logger.info(f"QR code saved to: {self.qr_code_path}")
            
            # Display QR in terminal (if possible)
            try:
                from pyqrcode import QRCode
                import qrcode_terminal
                # You'd need to extract QR data, but for now just notify
                print("\n[!] Please scan the QR code at:", self.qr_code_path)
            except:
                print(f"\n[!] QR Code saved to: {self.qr_code_path}")
            
            # Wait for login
            WebDriverWait(self.driver, 120).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"]'))
            )
            
            # Save session
            cookies = self.driver.get_cookies()
            with open(f"{self.session_path}/session.pkl", "wb") as f:
                pickle.dump(cookies, f)
            
            self.authenticated = True
            self.logger.info("Authentication successful")
            return True
            
        except Exception as e:
            self.logger.error(f"Authentication failed: {e}")
            return False
    
    async def send_message(self, contact, message, is_image=False, image_path=None):
        """Send message or media to contact"""
        if not self.authenticated:
            await self.authenticate()
        
        try:
            # Search for contact
            search_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
            )
            search_box.clear()
            search_box.send_keys(contact)
            time.sleep(2)
            
            # Click on contact
            contact_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, f'//span[@title="{contact}"]'))
            )
            contact_element.click()
            time.sleep(1)
            
            if is_image and image_path:
                # Send image
                attach_btn = self.driver.find_element(By.XPATH, '//div[@title="Attach"]')
                attach_btn.click()
                time.sleep(1)
                
                # Upload image
                image_input = self.driver.find_element(By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]')
                image_input.send_keys(os.path.abspath(image_path))
                time.sleep(2)
                
                # Send
                send_btn = self.driver.find_element(By.XPATH, '//span[@data-icon="send"]')
                send_btn.click()
                
            else:
                # Send text message
                msg_box = self.driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
                msg_box.send_keys(message)
                send_btn = self.driver.find_element(By.XPATH, '//button[@aria-label="Send"]')
                send_btn.click()
            
            self.logger.info(f"Message sent to {contact}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to send message: {e}")
            return False
    
    async def monitor_messages(self, callback):
        """Monitor incoming messages in real-time"""
        last_messages = set()
        
        while self.authenticated:
            try:
                # Get all message elements
                messages = self.driver.find_elements(By.XPATH, '//div[contains(@class, "message-in")]')
                
                for msg in messages[-10:]:  # Check last 10 messages
                    msg_id = msg.get_attribute("data-id")
                    if msg_id and msg_id not in last_messages:
                        last_messages.add(msg_id)
                        
                        # Extract message content
                        try:
                            text_element = msg.find_element(By.XPATH, './/span[contains(@class, "selectable-text")]')
                            text = text_element.text
                            sender = msg.find_element(By.XPATH, './/div[contains(@class, "copyable-text")]').get_attribute("data-pre-plain-text")
                            
                            # Callback with message data
                            await callback({
                                "sender": sender,
                                "text": text,
                                "timestamp": time.time()
                            })
                        except:
                            pass  # Might be media message
                
                # Check for new messages every second
                await asyncio.sleep(1)
                
            except Exception as e:
                self.logger.error(f"Monitoring error: {e}")
                break
    
    def close(self):
        """Clean shutdown"""
        if self.driver:
            self.driver.quit()
        self.authenticated = False

# WhatsApp Business API alternative
class WhatsAppBusinessAPI:
    """Official WhatsApp Business API integration"""
    
    def __init__(self, api_key, phone_id):
        self.api_key = api_key
        self.phone_id = phone_id
        self.base_url = "https://graph.facebook.com/v18.0"
        self.session = None
        
    async def initialize(self):
        """Initialize API session"""
        self.session = aiohttp.ClientSession(
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
        )
    
    async def send_media_message(self, to, media_url, caption=None):
        """Send media message via Business API"""
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "image",
            "image": {
                "link": media_url,
                "caption": caption or "WHYCRY Delivery"
            }
        }
        
        async with self.session.post(
            f"{self.base_url}/{self.phone_id}/messages",
            json=payload
        ) as response:
            return await response.json()
    
    async def close(self):
        """Close session"""
        if self.session:
            await self.session.close()

if __name__ == "__main__":
    # Test the WhatsApp controller
    async def test():
        wpp = EnhancedWhatsAppC2()
        wpp.create_stealth_driver()
        if await wpp.authenticate():
            print("Authentication successful!")
            await wpp.send_message("Test Contact", "WHYCRY Test Message")
        wpp.close()
    
    asyncio.run(test())
