from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import csv
import json
import logging
from pathlib import Path


Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

def get_driver():
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    options.add_argument("--disable-features=PasswordLeakDetection")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver

def load_user_csv( path ):
    users = []

    with open(path, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["username"] and row["password"]:
                users.append((
                    row["username"],
                    row["password"],
                    row.get("expected", ""),
                ))

    return users


def load_user_json( path ):
    users = []

    with open(path) as file:
        data = json.load(file)

        for user in data:
            users.append((user["username"],user["password"]))

    return users