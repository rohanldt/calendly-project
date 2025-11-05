# 🗓️ Mock Calendly API (FastAPI)

A lightweight mock API built using **FastAPI** that simulates Calendly-style appointment scheduling — including availability checks and booking functionality.

---

## 🚀 Features
- 📅 Fetch available appointment slots based on date and type  
- 🧾 Book a slot and save it to a JSON file  
- 💾 Persistent booking storage in `backend/data/bookings.json`  
- ⚡ Built with **FastAPI** + **Uvicorn** for blazing-fast performance

---

## 🧱 Project Structure
project_root/
│
├── backend/
│ ├── main.py # FastAPI application
│ └── data/
│ └── bookings.json # Booking data file (auto-created if missing)
│
├── requirements.txt # Python dependencies
└── README.md # Project instructions

yaml
Copy code

---

## 🧩 Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd <project-folder>
2. Create a virtual environment
bash
Copy code
python3 -m venv venv
3. Activate the virtual environment
Mac/Linux:

bash
Copy code
source venv/bin/activate
Windows (PowerShell):

bash
Copy code
venv\Scripts\activate
4. Install dependencies
bash
Copy code
pip install -r requirements.txt
5. Run the FastAPI server
bash
Copy code
uvicorn backend.main:app --reload
6. Open the API Docs
Go to 👉 http://127.0.0.1:8000/docs