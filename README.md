# 🏋️ Workout Tracker

A Python automation project that converts natural language workout descriptions into structured fitness data and automatically logs them into a Google Sheet.

Built using the Nutritionix Natural Language Exercise API and Sheety API.

## 🚀 Features

* Accepts workout descriptions in plain English
* Automatically identifies exercises performed
* Calculates:

  * Exercise Type
  * Duration
  * Calories Burned
* Records workout data with:

  * Date
  * Time
  * Exercise Name
  * Duration
  * Calories Burned
* Stores workout history in Google Sheets
* Uses environment variables for secure API key management

---

## 🛠️ Tech Stack

* Python
* Requests
* Nutritionix API
* Sheety API
* Python Dotenv
* Google Sheets

---

## 📂 Project Structure

```text
Workout-Tracker/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

### Step 1

The user enters a workout description:

```text
Ran 5km and cycled for 20 minutes
```

### Step 2

The Nutritionix API processes the natural language input and extracts exercise information.

Example response:

```json
{
  "name": "running",
  "duration_min": 30,
  "nf_calories": 320
}
```

### Step 3

The application formats the workout data with the current date and time.

### Step 4

The workout is automatically added to a Google Sheet using the Sheety API.

---

## 🔑 Environment Variables

Create a `.env` file in the root directory.

```env
APP_ID=your_nutritionix_app_id
API_KEY=your_nutritionix_api_key

SHEETY_TOKEN=your_sheety_bearer_token
SHEETY_URL=your_sheety_endpoint
```

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Rishi-59/Workout-Tracker.git

cd Workout-Tracker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install requests python-dotenv
```

---

## ▶️ Running the Project

```bash
python main.py
```

Example:

```text
What exercise you did today:

I ran 5 km and walked for 20 minutes
```

Output:

```text
Exercise Logged Successfully!

Date: 22/06/2026
Time: 07:45:20

Exercise: Running
Duration: 30 mins
Calories: 320 kcal
```

---

## 📊 Example Google Sheet Entry

| Date       | Time     | Exercise | Duration | Calories |
| ---------- | -------- | -------- | -------- | -------- |
| 22/06/2026 | 07:45:20 | Running  | 30       | 320      |
| 22/06/2026 | 08:15:10 | Walking  | 20       | 110      |

---

## 🎯 Learning Outcomes

This project demonstrates:

* REST API Integration
* Authentication using API Keys and Bearer Tokens
* Working with Environment Variables
* JSON Request and Response Handling
* Data Automation
* Google Sheets Integration
* Natural Language Processing APIs

---

## 🔮 Future Improvements

* Support Multiple Exercises in a Single Entry
* Weekly Fitness Reports
* Workout Analytics Dashboard
* Progress Charts
* Email Notifications
* Mobile App Integration
* Database Storage (PostgreSQL / SQLite)

---

## 👨‍💻 Author

**Kunal More**

Computer Science Engineering Student

Focused on AI Engineering, Automation, Data Science, and Software Development.

GitHub: https://github.com/Rishi-59
