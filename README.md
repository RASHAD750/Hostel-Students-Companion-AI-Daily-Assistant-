#  Hostel Students Companion (AI Daily Assistant)

An AI-powered daily assistant built with **Streamlit** and **Google Gemini API** to help hostel students manage:

-  Study Planning  
-  Nutrition & Meal Ideas  
-  Mental & Social Wellness  

This application provides personalized guidance based on the **Gemini 2.5 Flash model**.

---

##  Features

###  1. Personalized Study Planner

- Generates a structured **5-day study plan**
- Supports:
  - Multiple subjects
  - Adjustable study hours per day
  - Study goals (exam prep, project completion, revision, etc.)
  - Study techniques (Pomodoro, Deep Work, Mixed)
- Outputs:
  - Clean markdown schedule table
  - Actionable study tips

---

###  2. Quick Meal & Nutrition Guide

- Generates simple, hostel-friendly meal ideas
- Takes into account:
  - Available cooking equipment
  - Available ingredients
  - Dietary preferences or restrictions
- Produces:
  - Easy-to-follow recipes
  - Nutrition-focused suggestions

---

###  3. Mental & Social Wellness Coach

- Provides empathetic and actionable advice for:
  - Exam stress
  - Homesickness
  - Work-life balance
  - Sleep improvement
- Personalized responses based on optional user context

---

##  Project Structure

```
Hostel-Students-Companion/
│
├── app.py
├── hostel_students_companion_(ai_daily_assistant).py
├── requirements.txt
└── README.md
```

---

##  Tech Stack

- **Frontend & UI:** Streamlit  
- **AI Model:** Google Gemini (`gemini-2.5-flash`)  
- **Backend Logic:** Python  
- **API Integration:** google-genai  

---

##  Installation & Setup

### 1️. Clone the Repository

```bash
git clone https://github.com/your-username/hostel-students-companion.git
cd hostel-students-companion
```

---

### 2️. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

---

### 3️. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️. Get Gemini API Key

1. Go to Google AI Studio  
2. Generate your API Key  
3. Copy the key  

---

### 5️. Run the Application

```bash
streamlit run app.py
```

---

##  API Key Handling

- The API key is entered securely in the **Streamlit sidebar**
- Stored temporarily in `st.session_state`
- Not saved to disk
- Required before generating any AI response

If no key is provided, the app displays:

```
 API Key Required: Please enter a valid Gemini API key in the sidebar to use the assistant.
```

---

##  How It Works

1. User selects a tab (Study / Nutrition / Wellness)
2. User provides input data
3. A structured prompt is dynamically generated
4. Prompt is sent to Gemini model
5. AI response is rendered in clean Markdown format

Core API call:

```python
client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt_template
)
```

---

##  Notebook Version

A development notebook version is included:

```
hostel_students_companion_(ai_daily_assistant).py
```

Originally built in Google Colab and later converted into a Streamlit application.

---

##  Target Users

- University students  
- Hostel residents  
- Competitive exam aspirants  
- Students needing structured daily guidance  

---

##  Future Improvements

- Study progress tracking dashboard  
- Weekly performance analytics  
- Export study plan as PDF  
- Local database integration  
- Dark mode support  
- Deployment on Streamlit Cloud  

---

##  Error Handling

The app gracefully handles:

- Missing API key  
- Invalid API key  
- API connection errors  
- Unexpected runtime errors  

---

##  Example Use Case

**Scenario:**  
A student has 3 subjects, 4 hours daily, and wants exam revision using Pomodoro.

 The system generates:
- 5-day structured plan  
- Hour-wise schedule table  
- Smart study tips  

---
