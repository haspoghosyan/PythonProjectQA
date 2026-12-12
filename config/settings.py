import os

BASE_URL = os.getenv(
    "BASE_URL", "https://opensource-demo.orangehrmlive.com/web/index.php"
).rstrip("/")
LOGIN_URL = f"{BASE_URL}/auth/login"


VALID_USERNAME = os.getenv("ORANGEHRM_USER", "Admin")
VALID_PASSWORD = os.getenv("ORANGEHRM_PASS", "admin123")

TIMEOUT = int(os.getenv("TIMEOUT", "15"))