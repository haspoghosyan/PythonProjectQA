
import pytest

from config.test_data import (
    CONTACT, INVALID_DATE_TEMPLATE, INVALID_EMAIL, PERSONAL, REQUIRED, SUCCESS_TOAST,
)
from pages.my_info_page import MyInfoPage

@pytest.mark.positive
def test_tc_ed_01_update_personal_details(my_info):
    my_info.fill_personal_details(PERSONAL)
    assert SUCCESS_TOAST in my_info.save_and_get_toast()

    my_info.reload()
    my_info.wait_personal_ready()
    pattern = my_info.date_pattern()
    expected = {**PERSONAL, "male_selected": True}
    del expected["gender"]
    for key in ("license_expiry", "date_of_birth"):
        expected[key] = my_info.to_site_date(PERSONAL[key], pattern)
    assert my_info.read_personal_details() == expected


@pytest.mark.positive
def test_tc_ed_02_update_contact_details(my_info):
    my_info.open_contact_details()
    my_info.fill_contact_details(CONTACT)
    assert SUCCESS_TOAST in my_info.save_and_get_toast()

    my_info.reload()
    my_info.wait_contact_ready()
    assert my_info.read_contact_details() == CONTACT


@pytest.mark.positive
def test_tc_ed_03_employee_id_is_optional(my_info):
    """Employee Id may be left empty; the save still succeeds."""
    my_info.set_input(MyInfoPage.EMPLOYEE_ID, "")
    assert SUCCESS_TOAST in my_info.save_and_get_toast()

    my_info.reload()
    my_info.wait_personal_ready()
    assert my_info.get_input(MyInfoPage.EMPLOYEE_ID) == ""


# ------------------------------------------------------------------ negative
@pytest.mark.negative
@pytest.mark.parametrize(
    "case_id, group",
    [
        ("TC-ED-04 empty first name", MyInfoPage.FIRST_NAME),
        ("TC-ED-05 empty last name", MyInfoPage.LAST_NAME),
    ],
    ids=lambda v: v if isinstance(v, str) and v.startswith("TC") else None,
)
def test_required_name_fields(my_info, case_id, group):
    """First and last name are mandatory: saving with them empty shows 'Required'."""
    my_info.set_input(group, "")
    my_info.save()
    assert my_info.error_of(group) == REQUIRED


@pytest.mark.negative
def test_tc_ed_06_invalid_license_expiry_format(my_info):
    """A License Expiry Date in the wrong format is rejected."""
    my_info.set_input(MyInfoPage.LICENSE_EXPIRY, "15/05/2030")
    my_info.save()
    expected = INVALID_DATE_TEMPLATE.format(pattern=my_info.date_pattern())
    assert my_info.error_of(MyInfoPage.LICENSE_EXPIRY) == expected


@pytest.mark.negative
def test_tc_ed_07_invalid_date_of_birth_format(my_info):
    """A Date of Birth in the wrong format is rejected."""
    my_info.set_input(MyInfoPage.DATE_OF_BIRTH, "15/05/1995")
    my_info.save()
    expected = INVALID_DATE_TEMPLATE.format(pattern=my_info.date_pattern())
    assert my_info.error_of(MyInfoPage.DATE_OF_BIRTH) == expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "case_id, group",
    [
        ("TC-ED-08 invalid work email", MyInfoPage.WORK_EMAIL),
        ("TC-ED-09 invalid other email", MyInfoPage.OTHER_EMAIL),
    ],
    ids=lambda v: v if isinstance(v, str) and v.startswith("TC") else None,
)
def test_invalid_email_rejected(my_info, case_id, group):
    """A malformed email address on Contact Details is rejected with a format hint."""
    my_info.open_contact_details()
    my_info.set_input(group, "not-an-email")
    my_info.save()
    assert my_info.error_of(group) == INVALID_EMAIL
