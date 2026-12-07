# SecureNet — Python project for VS Code

## Run it on Windows
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m streamlit run app.py
```

If PowerShell blocks activation, use:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit opens a local browser page, usually http://localhost:8501.

## First demo
In the sidebar choose **Sample log**, then click **Collect and analyse**. The dashboard reads `data/sample_auth.log`, parses failed SSH login entries, stores them in SQLite, detects repeated failures and shows alerts.

## Optional MySQL
SQLite is the default and needs no server. To use MySQL:
1. Start MySQL Server and create a database named `securenet`.
2. Edit `.env`: set `DB_TYPE=mysql` and enter your host, username, password and database.
3. Restart Streamlit. Tables are created automatically. `schema.sql` is also provided.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Project modules
- `parser.py`: extracts failed SSH login records.
- `collector.py`: reads a log and sends parsed events to storage and detection.
- `detector.py`: threshold detection for repeated failed logins from one IP in a time window.
- `risk.py`: transparent likelihood × impact score.
- `database.py`: SQLite default, optional MySQL.
- `app.py`: Streamlit dashboard.

## Limitations
This is an educational prototype, not a production SIEM/IDS. It parses common OpenSSH failed-password lines only. It does not inspect packets, block IP addresses, or include dashboard authentication/RBAC. Detection is run on the events collected in that run. Sample log entries use documentation-only IP addresses and are synthetic, not real attack evidence. Capture your own screenshots and verify outputs before submitting the academic report.
