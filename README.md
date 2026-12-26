# Advanced Financial Control System

A Python desktop application for managing personal finances. It combines a CustomTkinter interface, a SQLite database, automatic balance reconciliation, and Dropbox synchronization.

**Language:** English | [Português](README_pt.md)

## Features

- **Overview:** combined balance, active bank accounts, editable account details and status, account creation and removal, category management, and a balance distribution chart.
- **Transactions:** record income and expenses with a category, account, description, amount, and date. Expenses can be split into monthly installments, with rounding differences applied to the last installment. Transactions can also be repeated monthly for 12 months.
- **Transfers:** move money between two different accounts. The app checks that the source has enough funds and records both sides of the transfer.
- **Statement:** filter transactions by date range and account, see the period balance, edit or delete entries, and export the filtered results to CSV or PDF.
- **Scheduled transactions:** future entries remain in the statement and are included in the account balance when their date is reached.
- **Dropbox database and backup:** the database file is `database.db` in the Dropbox app folder. At startup, the app downloads it and compares its revision timestamp with the local copy, keeping the newer one. When the app closes, it uploads the local database to Dropbox.
- **Display:** light or dark appearance follows the operating system when supported.

## Requirements

- Python 3
- Tkinter (on Debian/Ubuntu: `sudo apt install python3-tk`)
- Dropbox credentials for an app with access to the Dropbox app folder

Install the dependencies used by the application:

```bash
pip install customtkinter darkdetect dropbox matplotlib reportlab sqlmodel tkcalendar python-dotenv
```

## Dropbox setup

The database is stored in Dropbox at `/database.db` (the root of the app's Dropbox folder). The application also keeps a local working copy beside the app and synchronizes it at startup and shutdown.

1. Create or select a Dropbox API app with access to the app folder, and configure its permissions in the Dropbox developer console.
2. Obtain the app key, app secret, and OAuth refresh token for that app. Generate/manage the token in the Dropbox developer console; the application reads it from the local environment file.
3. Create or edit `src/.env` and set these values:

   ```dotenv
   APP_KEY=your_dropbox_app_key
   APP_SECRET=your_dropbox_app_secret
   REFRESH_TOKEN=your_dropbox_refresh_token
   ```

   Keep the real credentials private. Do not publish or commit them.
4. Make sure `database.db` exists in the app folder in Dropbox before the first launch. The app downloads that database during startup.

## Run

From the repository root:

```bash
python main.py
```

The app synchronizes the database before opening the main window. Closing the window starts a Dropbox backup; keep the app open until the backup window closes.

## Technology

Python, CustomTkinter, SQLModel/SQLAlchemy, SQLite, Dropbox SDK, Matplotlib, ReportLab, and TkCalendar.
