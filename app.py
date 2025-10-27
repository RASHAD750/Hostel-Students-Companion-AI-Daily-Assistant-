import streamlit as st
import os
import json
from google import genai
from google.genai.errors import APIError

# --- CONFIGURATION ---
st.set_page_config(layout="wide", page_title="Hostel Students Companion")

# --- GEMINI API SETUP ---
def setup_gemini_client():
    """Initializes the Gemini client using the API key from session state."""
    if 'gemini_api_key' not in st.session_state or not st.session_state.gemini_api_key:
        # Do not raise error here, let the generation step handle it gracefully
        return None
    try:
        # Use the stored API key to initialize the client
        client = genai.Client(api_key=st.session_state.gemini_api_key)
        return client
    except Exception:
        # If initialization fails (e.g., bad key format), return None
        return None

# --- SIDEBAR & API KEY INPUT ---
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Store API key securely in session state
    if 'gemini_api_key' not in st.session_state:
        st.session_state.gemini_api_key = ''

    st.markdown("1. Get your **Gemini API Key** from Google AI Studio.")
    
    api_key_input = st.text_input(
        "Enter your Gemini API Key:",
        type="password",
        value=st.session_state.gemini_api_key
    )
    
    if api_key_input:
        st.session_state.gemini_api_key = api_key_input
        # Note: Success message removed to prevent re-displaying on every rerun

# --- HELPER FUNCTION FOR GENAI CALL ---
def generate_response(prompt_template, model="gemini-2.5-flash"):
    """Handles the GenAI API call and error handling."""
    client = setup_gemini_client()
    if not client:
        return "🚨 **API Key Required:** Please enter a valid Gemini API key in the sidebar to use the assistant."
    
    try:
        with st.spinner("Assistant is thinking..."):
            response = client.models.generate_content(
                model=model,
                contents=prompt_template
            )
        return response.text
    except APIError as e:
        return f"🚨 API Error: Failed to connect or invalid API key. Please double-check your key. Details: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

# --- APP TABS ---
st.title("🏠 Hostel Students Companion (AI Daily Assistant)")
st.markdown("Your personalized AI guide for study, nutrition, and wellness, built with Gemini.")

tab_study, tab_nutrition, tab_wellness = st.tabs(["📚 Study Planner", "🍎 Nutrition Guide", "🧘 Daily Wellness"])

# --- 1. STUDY PLANNER TAB ---
with tab_study:
    st.header("📚 Personalized Study Planner")
    st.write("Get a custom study schedule and tips based on your current load.")

    col1, col2 = st.columns(2)
    
    with col1:
        subjects = st.text_area("List your current subjects (one per line):", 
                                value="Data Structures\nOperating Systems\nCalculus IV")
        time_per_day = st.slider("Total hours available for study per day:", 1, 8, 4)
    
    with col2:
        study_goal = st.selectbox("Your main study goal this week:", 
                                 ["Revise for a mid-term exam", "Complete a major project", 
                                  "Catch up on difficult topics", "General daily practice"])
        study_preference = st.radio("Preferred study method:", 
                                   ["Pomodoro Technique (25 min focus)", "Deep Work (long sessions)", "Mixed"])

    if st.button("Generate Study Plan", use_container_width=True):
        if subjects.strip():
            study_prompt = f"""
            You are an expert academic assistant for a university student.
            The student needs a personalized 5-day study plan.
            - Subjects: {subjects}
            - Total available study hours per day: {time_per_day}
            - Goal: {study_goal}
            - Preferred Technique: {study_preference}

            Create the plan in a clean, professional markdown format with a table for the schedule and a small section for actionable study tips.
            """
            response = generate_response(study_prompt)
            st.markdown(response)
        else:
            st.warning("Please list your subjects.")

# --- 2. NUTRITION GUIDE TAB ---
with tab_nutrition:
    st.header("🍎 Quick Meal & Nutrition Guide")
    st.write("Generate healthy, hostel-friendly meal ideas using minimal equipment and common ingredients.")

    col3, col4 = st.columns(2)
    
    with col3:
        meals_needed = st.multiselect("Meals you need help with:", 
                                       ["Breakfast", "Lunch", "Dinner", "Snacks"], 
                                       default=["Dinner", "Snacks"])
        equipment = st.text_input("Available cooking equipment (e.g., induction cooker, microwave):", 
                                  value="Induction cooker, single pan")
    
    with col4:
        ingredients = st.text_area("Common ingredients you usually have:", 
                                   value="Eggs, bread, rice, lentils, seasonal vegetables")
        
        diet_notes = st.text_input("Any diet restrictions or goals (e.g., high protein, low spice):", 
                                  value="High protein for workouts")

    if st.button("Generate Meal Ideas", use_container_width=True):
        nutrition_prompt = f"""
        You are a quick and creative hostel chef assistant.
        The student needs simple, healthy meal ideas.
        - Meals needed: {', '.join(meals_needed)}
        - Available Equipment: {equipment}
        - Available Ingredients: {ingredients}
        - Diet Notes: {diet_notes}

        Provide two specific, easy-to-follow meal ideas for the requested meals in markdown. Focus on simplicity, nutrition, and common ingredients.
        """
        response = generate_response(nutrition_prompt)
        st.markdown(response)


# --- 3. DAILY WELLNESS TAB ---
with tab_wellness:
    st.header("🧘 Mental & Social Wellness Coach")
    st.write("Get quick, relevant advice on managing stress, loneliness, or study burnout.")

    wellness_topic = st.selectbox("What challenge are you facing today?",
                                   ["Managing exam stress and anxiety", 
                                    "Dealing with homesickness or loneliness", 
                                    "Finding time for hobbies and social life",
                                    "Improving sleep quality in the hostel"])
    
    st.write("---")
    personal_context = st.text_area("Add any personal context (optional):", 
                                    placeholder="I have an exam in 3 days and can't focus.")

    if st.button("Get Wellness Advice", use_container_width=True):
        wellness_prompt = f"""
        You are a compassionate and practical student wellness coach.
        The student is facing the challenge: {wellness_topic}.
        Additional context: {personal_context if personal_context else 'None provided.'}

        Provide a short, empathetic, and actionable response (around 3-4 paragraphs) in markdown, focused on coping strategies and small, easy steps the student can take today.
        """
        response = generate_response(wellness_prompt)
        st.markdown(response)
