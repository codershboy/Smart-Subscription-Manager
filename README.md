# Smart Subscription Manager

A lightweight, offline desktop application to track and manage all your subscriptions — built with Python and CustomTkinter.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey)

## Features

- **Add, Edit & Delete** subscriptions with name, pricing, billing cycle, and dates
- **Days Remaining** countdown with color-coded urgency (green → orange → red → expired)
- **Finish & Export** — mark a subscription as finished and auto-export its details to an Excel file
- **Dark / Light / System** appearance mode toggle
- **Offline-first** — all data stored locally in SQLite, no internet required
- **Custom Icons** — optionally attach an icon image to each subscription

## Screenshots

> _Add screenshots of the app here after running it._

## Tech Stack

| Component | Technology |
|---|---|
| UI Framework | [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) |
| Database | SQLite3 (built-in) |
| Excel Export | Pandas + openpyxl |
| Image Handling | Pillow |

## Project Structure

```
Smart Subscription Manager/
├── main.py                        # Entry point
├── run.sh                         # Launch script (macOS/Linux)
├── requirements.txt               # Python dependencies
├── backend/
│   ├── __init__.py
│   ├── database.py                # SQLite setup & connection
│   └── subscription_manager.py   # CRUD & export logic
├── ui/
│   ├── __init__.py
│   ├── app.py                     # Main application window
│   ├── subscription_card.py      # Subscription card widget
│   └── add_subscription_dialog.py # Add/Edit dialog
├── assets/                        # Store subscription icons here
└── exports/                       # Finished subscription Excel files
```

## Setup & Run

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/smart-subscription-manager.git
cd smart-subscription-manager
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate       # macOS/Linux
# venv\Scripts\activate        # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
# Option A: Using the shell script (macOS/Linux)
chmod +x run.sh
./run.sh

# Option B: Directly with Python
export PYTHONPATH=$(pwd)
python main.py
```

## Usage

1. Click **"Add Subscription"** in the sidebar to create a new entry
2. Fill in the name, price, billing cycle, start date, and expiry date
3. View all active subscriptions as cards with days-remaining countdowns
4. Use **Edit** to modify, **Finish Subscription** to archive & export to Excel, or **Delete** to remove
5. Toggle between **Dark**, **Light**, and **System** themes from the sidebar

## License

This project is licensed under the MIT License.
