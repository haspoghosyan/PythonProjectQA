**Application under test:** OrangeHRM demo – https://opensource-demo.orangehrmlive.com
**Functionality:** Employee Details (My Info → Personal Details and Contact Details)
**Precondition (every test):** logged in as `Admin` / `admin123` (public demo credentials).

| ID | Type | Scenario | Steps | Expected result |
|----|------|----------|-------|-----------------|
| TC-ED-01 | Positive | Update Personal Details | Fill first/middle/last name, Employee Id, Other Id, licence number and expiry, nationality, marital status, date of birth, gender → Save → reload page | Toast contains `Successfully Updated`; after reload every field equals the entered value |
| TC-ED-02 | Positive | Update Contact Details | Open Contact Details → fill street 1/2, city, state, zip, country, home/mobile/work phone, work and other email → Save → reload | Toast contains `Successfully Updated`; after reload every field equals the entered value |
| TC-ED-03 | Positive | Employee Id is optional | Clear Employee Id → Save → reload | Toast `Successfully Updated`; Employee Id is empty after reload |
| TC-ED-04 | Negative | Empty first name | Clear First Name → Save | Field error `Required` under First Name |
| TC-ED-05 | Negative | Empty last name | Clear Last Name → Save | Field error `Required` under Last Name |
| TC-ED-06 | Negative | Invalid licence expiry format | Enter `15/05/2030` in License Expiry Date → Save | Error `Should be a valid date in <site format> format` |
| TC-ED-07 | Negative | Invalid date of birth format | Enter `15/05/1995` in Date of Birth → Save | Error `Should be a valid date in <site format> format` |
| TC-ED-08 | Negative | Invalid work email | Contact Details: Work Email = `not-an-email` → Save | Error `Expected format: admin@example.com` |
| TC-ED-09 | Negative | Invalid other email | Contact Details: Other Email = `not-an-email` → Save | Error `Expected format: admin@example.com` |

Test data is in `config/test_data.py`. The demo site expects dates as `yyyy-dd-mm`; the tests read the
format from the input placeholder, so they adapt automatically if it changes.