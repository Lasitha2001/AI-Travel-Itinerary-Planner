# AI Travel Itinerary Planner ✈️

A Python **command-line application** that helps users **plan, manage, and enhance** their travel itineraries using **Object-Oriented Programming** and **OpenAI’s AI assistance**.

---

## 📌 Features
- 🗂 **Manage Destinations** — Add, remove, update, view, and search destinations.  
- 💾 **Persistent Storage** — Save and load itineraries from a JSON file.  
- 📅 **Sorting Options** — Sort destinations by date or budget.  
- 🤖 **AI-Powered Assistance** — Generate daily travel itineraries and budget-saving tips using the OpenAI API.  
- ✅ **Input Validation** — Ensures correct date format, positive budget, and at least one activity.  

---

## 🛠 Tech Stack
- **Python 3**
- **OOP Principles** (Classes & Objects)
- **OpenAI API**
- **JSON File Handling**
- **Tabulate** for table formatting

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository:
```bash
git clone https://github.com/Lasitha2001/AI-Travel-Itinerary-Planner.git
```

### 2️⃣ Navigate to the project directory:
```bash
cd AI-Travel-Itinerary-Planner
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Add OpenAI API Key
Create a `.env` file in the AI-Travel-Itinerary-Planner folder:
```env
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Usage
Run the application:
```bash
python main.py

```

Follow the **menu options** to:
- Add destinations
- Remove destinations
- Update trip details
- View all trips in a table
- Search trips by city
- Get AI-generated itineraries & tips

---

---

## 📌 Example JSON Data Format
```json
[
    {
        "city": "Paris",
        "country": "France",
        "start_date": "2025-08-10",
        "end_date": "2025-08-15",
        "budget": 1200,
        "activities": ["Eiffel Tower", "Louvre Museum"]
    },
    {
        "city": "Tokyo",
        "country": "Japan",
        "start_date": "2025-09-01",
        "end_date": "2025-09-07",
        "budget": 1800,
        "activities": ["Shinjuku", "Mount Fuji Tour"]
    }
]
```

---

💡 *Created with ❤️ using Python and OpenAI API.*
