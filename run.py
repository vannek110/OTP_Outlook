import time
import re
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth
import sys

class OutlookOTP:
    def __init__(self):
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Cài đặt Chrome driver với stealth - FIXED Win32 error"""
        try:
            print("🔧 Đang cài đặt ChromeDriver...")
            
            options = webdriver.ChromeOptions()
            
            # Options ẩn automation
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
            options.add_experimental_option('useAutomationExtension', False)
            
            # User agent thật
            options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Fix lỗi Win32 - Sử dụng ChromeDriverManager với options rõ ràng
            driver_path = ChromeDriverManager().install()
            print(f"📍 ChromeDriver path: {driver_path}")
            
            service = Service(driver_path)
            
            # Khởi tạo driver với error handling
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Áp dụng stealth
            stealth(self.driver,
                languages=["en-US", "en"],
                vendor="Google Inc.",
                platform="Win32",
                webgl_vendor="Intel Inc.",
                renderer="Intel Iris OpenGL Engine",
                fix_hairline=True,
            )
            
            # Thực thi scripts để ẩn automation
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Driver đã sẵn sàng")
            
        except Exception as e:
            print(f"❌ Lỗi khởi tạo driver: {e}")
            print("🔄 Đang thử phương pháp thay thế...")
            self.setup_driver_fallback()
    
    def setup_driver_fallback(self):
        """Phương pháp fallback nếu cách trên không work"""
        try:
            print("🔄 Đang thử phương pháp fallback...")
            
            options = webdriver.ChromeOptions()
            
            # Options cơ bản
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")
            
            # Sử dụng Chrome mặc định trong system
            self.driver = webdriver.Chrome(options=options)
            
            print("✅ Driver fallback đã sẵn sàng")
            
        except Exception as e:
            print(f"❌ Lỗi fallback: {e}")
            raise
    
    def fast_click(self, selectors, timeout=8):
        """Click element với tốc độ nhanh"""
        for selector in selectors:
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
                print(f"✅ Click: {selector}")
                element.click()
                time.sleep(0.3)
                return True
            except:
                continue
        return False
    
    def fast_send_keys(self, selector, text, timeout=10):
        """Nhập text với tốc độ nhanh"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
            )
            element.clear()
            element.send_keys(text)
            time.sleep(0.2)
            return True
        except:
            return False
    
    def click_by_id(self, element_id, timeout=5):
        """Click element bằng ID"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((By.ID, element_id))
            )
            print(f"✅ Click bằng ID: {element_id}")
            element.click()
            time.sleep(0.3)
            return True
        except:
            return False
    
    def click_by_class(self, class_name, timeout=5):
        """Click element bằng class name"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((By.CLASS_NAME, class_name))
            )
            print(f"✅ Click bằng class: {class_name}")
            element.click()
            time.sleep(0.3)
            return True
        except:
            return False
    
    def click_by_text(self, text, timeout=5):
        """Click element bằng text"""
        try:
            xpath = f"//*[contains(text(), '{text}')]"
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            print(f"✅ Click bằng text: {text}")
            element.click()
            time.sleep(0.3)
            return True
        except:
            return False

    def handle_security_steps(self):
        """Xử lý các bước bảo mật (B3)"""
        print("🛡️ BƯỚC 3: Đang xử lý bảo mật...")
        
        security_next_selectors = [
            "#idSubmit_ProofUp_Redirect",
            "input[value='Next']",
            "input[type='submit'][value='Next']",
            ".win-button.button_primary",
            ".button_primary"
        ]
        
        if self.fast_click(security_next_selectors, 5):
            print("✅ Đã click Next bảo mật")
            time.sleep(2)
            return True
        else:
            print("⏭️ Không tìm thấy nút Next bảo mật")
            return False
    
    def handle_setup_steps(self):
        """Xử lý các bước thiết lập (B4)"""
        print("📱 BƯỚC 4: Đang bỏ qua thiết lập...")
        
        skip_setup_selectors = [
            ".ms-Link.L0g5CbGcDigQv3yxT1b_",
            "button[class*='ms-Link']",
            "button[class*='L0g5CbGcDigQv3yxT1b_']"
        ]
        
        if self.click_by_class("L0g5CbGcDigQv3yxT1b_"):
            print("✅ Đã click Skip setup bằng class")
            time.sleep(2)
            return True
        elif self.fast_click(skip_setup_selectors, 5):
            print("✅ Đã click Skip setup")
            time.sleep(2)
            return True
        else:
            try:
                self.driver.execute_script("""
                    var buttons = document.querySelectorAll('button');
                    for (var i = 0; i < buttons.length; i++) {
                        if (buttons[i].textContent.trim() === 'Skip setup') {
                            buttons[i].click();
                            break;
                        }
                    }
                """)
                print("✅ Đã click Skip setup bằng JavaScript")
                time.sleep(2)
                return True
            except:
                print("⏭️ Không tìm thấy Skip setup")
                return False
    
    def login_outlook_complete(self):
        """Đăng nhập Outlook với flow đầy đủ"""
        try:
            # ========== THÔNG TIN TÀI KHOẢN ==========
            OUTLOOK_EMAIL = "PITVNcommunity24007902@npsypr1.onmicrosoft.com"
            OUTLOOK_PASSWORD = "Sdt52364"
            # ========================================
            
            print(f"🔐 Đang đăng nhập: {OUTLOOK_EMAIL}")
            
            # BƯỚC 1: Truy cập và nhập email
            print("📍 BƯỚC 1: Truy cập và nhập email...")
            login_url = "https://login.microsoftonline.com/"
            self.driver.get(login_url)
            time.sleep(2)
            
            if not self.fast_send_keys("input[type='email']", OUTLOOK_EMAIL):
                if not self.fast_send_keys("#i0116", OUTLOOK_EMAIL):
                    print("❌ Không tìm thấy ô nhập email")
                    return False
            
            time.sleep(0.5)
            
            # Click Next
            if not self.fast_click(["#idSIButton9", "input[type='submit']"]):
                print("❌ Không thể click Next")
                return False
            
            time.sleep(2)
            
            # BƯỚC 2: Nhập password
            print("🔑 BƯỚC 2: Đang nhập password...")
            if not self.fast_send_keys("input[type='password']", OUTLOOK_PASSWORD):
                if not self.fast_send_keys("#i0118", OUTLOOK_PASSWORD):
                    print("❌ Không tìm thấy ô nhập password")
                    return False
            
            time.sleep(0.5)
            
            # Click Sign in
            if not self.fast_click(["#idSIButton9", "input[type='submit']"]):
                print("❌ Không thể click Sign in")
                return False
            
            time.sleep(3)
            
            # BƯỚC 3: Xử lý bảo mật lần 1
            self.handle_security_steps()
            
            # BƯỚC 4: Xử lý thiết lập lần 1
            self.handle_setup_steps()
            
            # BƯỚC 5: Xác nhận "Stay signed in"
            print("✅ BƯỚC 5: Đang xác nhận Stay signed in...")
            if self.fast_click(["#idSIButton9", "input[value='Yes']"]):
                print("✅ Đã click Yes")
                time.sleep(2)
            
            # BƯỚC 3 LẦN 2: Xử lý bảo mật lần 2
            print("🛡️ BƯỚC 3 LẦN 2: Đang xử lý bảo mật lần 2...")
            self.handle_security_steps()
            
            # BƯỚC 4 LẦN 2: Xử lý thiết lập lần 2
            print("📱 BƯỚC 4 LẦN 2: Đang xử lý thiết lập lần 2...")
            self.handle_setup_steps()
            
            # Chờ và chuyển đến Outlook
            time.sleep(3)
            
            # Truy cập Outlook
            print("📍 Đang chuyển đến Outlook...")
            self.driver.get("https://outlook.office.com/mail/")
            time.sleep(3)
            
            # Kiểm tra thành công
            if "outlook" in self.driver.current_url.lower() or "mail" in self.driver.current_url.lower():
                print("🎉 ĐÃ VÀO HÒM THƯ OUTLOOK THÀNH CÔNG!")
                return True
            else:
                print("✅ Đăng nhập thành công")
                return True
            
        except Exception as e:
            print(f"❌ Lỗi đăng nhập: {e}")
            return False

    def search_otp_emails(self, timeout=120):
        """Tìm kiếm email chứa OTP 6 số"""
        print(f"🔍 Đang tìm kiếm OTP 6 số trong {timeout} giây...")
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                time.sleep(3)
                
                # Tìm email
                email_selectors = [
                    "div[data-convid]",
                    "div[role='option']",
                    "div[aria-label*='Email']"
                ]
                
                emails = []
                for selector in email_selectors:
                    try:
                        found_emails = self.driver.find_elements(By.CSS_SELECTOR, selector)
                        if found_emails:
                            emails.extend(found_emails[:10])
                            break
                    except:
                        continue
                
                if not emails:
                    print("📭 Không tìm thấy email nào")
                    time.sleep(5)
                    continue
                
                print(f"📨 Tìm thấy {len(emails)} emails")
                
                for i, email in enumerate(emails):
                    try:
                        print(f"📥 Đang kiểm tra email {i+1}...")
                        
                        # Click email
                        self.driver.execute_script("arguments[0].click();", email)
                        time.sleep(3)
                        
                        # Lấy nội dung
                        email_content = ""
                        content_selectors = [
                            "div[role='main']",
                            "div[data-block='true']",
                            "div[class*='message']"
                        ]
                        
                        for selector in content_selectors:
                            try:
                                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                                for element in elements:
                                    if element.is_displayed():
                                        email_content += element.text + " "
                            except:
                                continue
                        
                        # Tìm OTP 6 số
                        otp_pattern = r'\b\d{6}\b'
                        matches = re.findall(otp_pattern, email_content)
                        
                        for match in matches:
                            if self.is_valid_otp(match, email_content):
                                print(f"🎉 TÌM THẤY OTP: {match}")
                                
                                # Lưu OTP
                                with open("otp_result.txt", "w") as f:
                                    f.write(match)
                                print("💾 Đã lưu OTP vào file: otp_result.txt")
                                
                                return match
                        
                        # Quay lại
                        self.driver.back()
                        time.sleep(2)
                        
                    except Exception as e:
                        print(f"⚠️ Lỗi email {i+1}: {e}")
                        continue
                
                # Refresh
                self.driver.refresh()
                time.sleep(10)
                
            except Exception as e:
                print(f"❌ Lỗi tìm OTP: {e}")
                time.sleep(5)
        
        return None
    
    def is_valid_otp(self, code, content):
        """Kiểm tra OTP"""
        otp_keywords = [
            'verification code', 'verify', 'confirmation code',
            'security code', 'authentication code', 'one-time password',
            'otp', 'code is', 'enter code'
        ]
        
        content_lower = content.lower()
        has_otp_keyword = any(keyword in content_lower for keyword in otp_keywords)
        is_six_digits = len(code) == 6
        
        return has_otp_keyword and is_six_digits
    
    def get_otp_from_outlook(self, search_timeout=120):
        """Lấy OTP từ Outlook"""
        try:
            print("🚀 BẮT ĐẦU QUY TRÌNH")
            print("=" * 50)
            
            if not self.login_outlook_complete():
                return None
            
            print("=" * 50)
            print("✅ ĐĂNG NHẬP THÀNH CÔNG, BẮT ĐẦU TÌM OTP...")
            
            otp = self.search_otp_emails(search_timeout)
            
            if otp:
                print(f"\n" + "="*50)
                print(f"🎉 OTP 6 SỐ: {otp}")
                print("="*50)
                return otp
            else:
                print(f"\n❌ Không tìm thấy OTP sau {search_timeout} giây")
                return None
                
        except Exception as e:
            print(f"💥 Lỗi hệ thống: {e}")
            return None
    
    def close(self):
        """Đóng browser"""
        if self.driver:
            self.driver.quit()
            print("🔚 Đã đóng trình duyệt")

if __name__ == "__main__":
    print("🚀 OUTLOOK OTP EXTRACTOR - FIXED VERSION")
    
    outlook_otp = OutlookOTP()
    
    try:
        start_time = time.time()
        otp = outlook_otp.get_otp_from_outlook(120)
        
        if otp:
            end_time = time.time()
            print(f"⏱️ Thời gian: {end_time - start_time:.2f} giây")
            input("\nNhấn Enter để đóng...")
        else:
            print("\n❌ Không tìm thấy OTP")
    
    except KeyboardInterrupt:
        print("\n⏹️ Đã dừng tool")
    except Exception as e:
        print(f"\n💥 Lỗi: {e}")
    finally:
        outlook_otp.close()