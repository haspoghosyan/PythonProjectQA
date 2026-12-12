
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

_GROUP = "ancestor::div[contains(@class,'oxd-input-group')]"
_ERROR = "//span[contains(@class,'oxd-input-field-error-message')]"


class Field(str):

    def __new__(cls, group, input_xpath=None):
        obj = super().__new__(cls, group)
        obj.input_xpath = input_xpath or f"{group}//input"
        return obj


def by_label(label):

    return Field(f'//label[normalize-space()="{label}"]/{_GROUP}')


def by_input_name(name):

    return Field(f"//input[@name='{name}']/{_GROUP}", f"//input[@name='{name}']")


class MyInfoPage(BasePage):
    MENU = (By.XPATH, "//span[normalize-space()='My Info']")
    PERSONAL_TAB = (By.XPATH, "//a[normalize-space()='Personal Details']")
    CONTACT_TAB = (By.XPATH, "//a[normalize-space()='Contact Details']")
    SAVE = (By.XPATH, "(//button[normalize-space()='Save'])[1]")
    TOAST = (By.CSS_SELECTOR, "div.oxd-toast-content")
    LOADER = (By.CSS_SELECTOR, ".oxd-form-loader")
    FIRST_NAME_INPUT = (By.XPATH, "//input[@name='firstName']")
    STREET1_INPUT = (By.XPATH, by_label("Street 1") + "//input")

    # ------------------------------------------------------------ navigation
    def open_personal_details(self):
        self.click(self.MENU)
        self.wait_personal_ready()
        return self

    def open_contact_details(self):
        self.click(self.CONTACT_TAB)
        self.wait_contact_ready()
        return self

    def reload(self):
        self.driver.refresh()

    def wait_personal_ready(self):
        self.wait.until(lambda d: self.value_of(self.FIRST_NAME_INPUT) != "")
        self.wait.until(EC.invisibility_of_element_located(self.LOADER))

    def wait_contact_ready(self):
        self.visible(self.STREET1_INPUT)
        self.wait.until(EC.invisibility_of_element_located(self.LOADER))

    # ------------------------------------------------------------ date format
    def date_pattern(self):

        el = self.visible((By.XPATH, self.DATE_OF_BIRTH + "//input"))
        return el.get_attribute("placeholder") or "yyyy-mm-dd"

    @staticmethod
    def to_site_date(iso_date, pattern):

        year, month, day = iso_date.split("-")
        return pattern.replace("yyyy", year).replace("mm", month).replace("dd", day)


    def set_input(self, group, value):
        self.set_text((By.XPATH, group.input_xpath), value)

    def get_input(self, group):
        return self.value_of((By.XPATH, group.input_xpath))

    def choose_option(self, group, option):
        self.click((By.XPATH, group + "//div[contains(@class,'oxd-select-text')]"))
        self.click(
            (By.XPATH, f"//div[contains(@class,'oxd-select-option')]//span[normalize-space()='{option}']")
        )

    def get_selected(self, group):
        return self.text_of(
            (By.XPATH, group + "//div[contains(@class,'oxd-select-text-input')]")
        )

    def error_of(self, group):

        def shown(driver):
            for el in driver.find_elements(By.XPATH, group + _ERROR):
                if el.is_displayed() and el.text.strip():
                    return el.text.strip()
            return False

        return self.wait.until(shown)


    def save(self):
        self.wait.until(EC.invisibility_of_element_located(self.LOADER))
        self.click(self.SAVE)

    def save_and_get_toast(self):

        self.save()
        text = self.text_of(self.TOAST)
        self.wait.until(EC.invisibility_of_element_located(self.TOAST))
        self.wait.until(EC.invisibility_of_element_located(self.LOADER))
        return text


    FIRST_NAME = by_input_name("firstName")
    MIDDLE_NAME = by_input_name("middleName")
    LAST_NAME = by_input_name("lastName")
    EMPLOYEE_ID = by_label("Employee Id")
    OTHER_ID = by_label("Other Id")
    LICENSE_NUMBER = by_label("Driver's License Number")
    LICENSE_EXPIRY = by_label("License Expiry Date")
    NATIONALITY = by_label("Nationality")
    MARITAL_STATUS = by_label("Marital Status")
    DATE_OF_BIRTH = by_label("Date of Birth")

    def fill_personal_details(self, d):
        pattern = self.date_pattern()
        self.set_input(self.FIRST_NAME, d["first_name"])
        self.set_input(self.MIDDLE_NAME, d["middle_name"])
        self.set_input(self.LAST_NAME, d["last_name"])
        self.set_input(self.EMPLOYEE_ID, d["employee_id"])
        self.set_input(self.OTHER_ID, d["other_id"])
        self.set_input(self.LICENSE_NUMBER, d["license_number"])
        self.set_input(self.LICENSE_EXPIRY, self.to_site_date(d["license_expiry"], pattern))
        self.choose_option(self.NATIONALITY, d["nationality"])
        self.choose_option(self.MARITAL_STATUS, d["marital_status"])
        self.set_input(self.DATE_OF_BIRTH, self.to_site_date(d["date_of_birth"], pattern))
        self.click((By.XPATH, f"//label[normalize-space()='{d['gender']}']"))

    def read_personal_details(self):
        gender_radio = (By.XPATH, "//label[normalize-space()='Male']//input")
        return {
            "first_name": self.get_input(self.FIRST_NAME),
            "middle_name": self.get_input(self.MIDDLE_NAME),
            "last_name": self.get_input(self.LAST_NAME),
            "employee_id": self.get_input(self.EMPLOYEE_ID),
            "other_id": self.get_input(self.OTHER_ID),
            "license_number": self.get_input(self.LICENSE_NUMBER),
            "license_expiry": self.get_input(self.LICENSE_EXPIRY),
            "nationality": self.get_selected(self.NATIONALITY),
            "marital_status": self.get_selected(self.MARITAL_STATUS),
            "date_of_birth": self.get_input(self.DATE_OF_BIRTH),
            "male_selected": self.driver.find_element(*gender_radio).is_selected(),
        }


    STREET1 = by_label("Street 1")
    STREET2 = by_label("Street 2")
    CITY = by_label("City")
    STATE = by_label("State/Province")
    ZIP = by_label("Zip/Postal Code")
    COUNTRY = by_label("Country")
    HOME = by_label("Home")
    MOBILE = by_label("Mobile")
    WORK = by_label("Work")
    WORK_EMAIL = by_label("Work Email")
    OTHER_EMAIL = by_label("Other Email")

    def fill_contact_details(self, d):
        self.set_input(self.STREET1, d["street1"])
        self.set_input(self.STREET2, d["street2"])
        self.set_input(self.CITY, d["city"])
        self.set_input(self.STATE, d["state"])
        self.set_input(self.ZIP, d["zip"])
        self.choose_option(self.COUNTRY, d["country"])
        self.set_input(self.HOME, d["home"])
        self.set_input(self.MOBILE, d["mobile"])
        self.set_input(self.WORK, d["work"])
        self.set_input(self.WORK_EMAIL, d["work_email"])
        self.set_input(self.OTHER_EMAIL, d["other_email"])

    def read_contact_details(self):
        return {
            "street1": self.get_input(self.STREET1),
            "street2": self.get_input(self.STREET2),
            "city": self.get_input(self.CITY),
            "state": self.get_input(self.STATE),
            "zip": self.get_input(self.ZIP),
            "country": self.get_selected(self.COUNTRY),
            "home": self.get_input(self.HOME),
            "mobile": self.get_input(self.MOBILE),
            "work": self.get_input(self.WORK),
            "work_email": self.get_input(self.WORK_EMAIL),
            "other_email": self.get_input(self.OTHER_EMAIL),
        }
