## Setup

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

The tests open Chrome and run all 9 scenarios (about 3–4 minutes).
Reports are generated in `reports/report.html` and `reports/results.xml`.

### Run the tests and open the report (Windows PowerShell)

```powershell
pytest; start reports\report.html
```