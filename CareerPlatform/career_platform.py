"""
╔══════════════════════════════════════════════════════════════════════════╗
║     CAREER COMPASS AI - Enhanced Edition with Full Tamil Support        ║
║     3D Animations | Complete Bilingual | Advanced UI                    ║
╚══════════════════════════════════════════════════════════════════════════╝

HOW TO RUN:
  1. pip install streamlit pandas matplotlib plotly fpdf2 scikit-learn
  2. streamlit run career_compass_ai.py

ADMIN LOGIN: username=admin  password=admin123
"""

import streamlit as st
import sqlite3, json, os, re, math, random, hashlib, datetime, io, base64
from pathlib import Path
import pandas as pd

try:
    import plotly.graph_objects as go
    import plotly.express as px
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

try:
    from fpdf import FPDF
    HAS_FPDF = True
except ImportError:
    HAS_FPDF = False

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    import numpy as np
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

st.set_page_config(
    page_title="Career Compass AI | கரியர் கம்பாஸ் AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════════════════════════
#  FULL TRANSLATIONS - English & Tamil (COMPLETE UI coverage)
# ══════════════════════════════════════════════════════════════════════════════
TRANSLATIONS = {
    "en": {
        # App
        "app_title": "🧭 Career Compass AI",
        "app_subtitle": "Your AI-Powered Career Counseling Platform",
        "ai_career_guide": "AI Career Guide",
        # Nav
        "home": "Home", "register": "Register", "quiz": "Career Quiz",
        "results": "Career Results", "roadmap": "Roadmap", "dashboard": "Dashboard",
        "admin": "Admin Panel", "chatbot": "AI Chatbot",
        # Home
        "welcome": "Welcome to Career Compass AI",
        "welcome_sub": "Discover your perfect career path with AI-powered guidance",
        "explore_careers": "Explore 1000+ Careers",
        "start_journey": "Start Your Journey",
        "platform_stats": "Platform Stats",
        "career_paths": "Career Paths",
        "users_registered": "Users Registered",
        "education_coverage": "Education Coverage",
        "languages": "Languages",
        "all_levels": "All Levels",
        "explore_platform": "Explore Career Compass AI",
        "click_expand": "Click on any section to expand. Each section has deeper details!",
        "quick_questions": "Quick Questions",
        "clear_chat": "Clear Chat",
        # Register
        "name": "Full Name",
        "age": "Age",
        "education": "Education Level",
        "interests": "Interests (select all that apply)",
        "skills": "Skills (select all that apply)",
        "free_text": "Describe yourself in your own words",
        "free_text_placeholder": "e.g. I love drawing and always wanted to work in the film industry. I'm good at maths too...",
        "submit": "Submit & Get AI Recommendations",
        "enter_name": "Please enter your name!",
        "analyzing": "AI is analyzing your profile...",
        "profile_saved": "Profile saved! Found {n} career matches for you!",
        # Quiz
        "quiz_title": "Career Discovery Quiz",
        "quiz_sub": "Answer these 8 smart questions to find your ideal career",
        "question_of": "Question {i} of {total}",
        "quiz_complete": "Quiz complete! {n} questions answered.",
        "quiz_done_msg": "Your quiz answers have been added to career matching. Register to see results!",
        "retake_quiz": "Retake Quiz",
        "register_profile": "Register Profile",
        # Results
        "recommended": "Recommended Careers For You",
        "showing_matches": "Showing {n} career matches for {name}",
        "filter_category": "Filter by Category",
        "sort_by": "Sort by",
        "match_score": "Match Score",
        "salary": "Salary",
        "demand": "Demand",
        "match": "Match",
        "download_pdf": "Download Career Roadmap PDF",
        "generate_pdf": "Generate & Download Career Roadmap PDF",
        "download_pdf_btn": "Download PDF",
        "download_txt_btn": "Download Report (TXT)",
        "install_fpdf": "Tip: run pip install fpdf2 for styled PDF output.",
        "no_recs": "No recommendations yet! Please complete Registration or Quiz first.",
        "save_career": "Save Career",
        "saved": "Saved!",
        # Roadmap
        "steps": "Steps to Success",
        "skills_needed": "Skills Needed",
        "salary_range": "Salary Range (INR/year)",
        "job_demand": "Job Demand",
        "category": "Category",
        "education_needed": "Min Education",
        "career_roadmap": "Career Roadmap",
        "roadmap_details": "Roadmap Details",
        "skills_radar": "Skills Radar",
        "no_career_selected": "No career selected. Go to Results and click Roadmap for a career.",
        "go_results": "Go to Results",
        "download_this_roadmap": "Download This Career Roadmap as PDF",
        # Dashboard
        "dashboard_title": "My Dashboard",
        "profile": "Profile",
        "profile_completion": "Profile Completion",
        "complete_profile": "Complete your profile first to see the dashboard!",
        "register_now": "Register Now",
        "badges": "Your Badges",
        "earn_badges": "Complete your profile and quiz to earn badges!",
        "saved_careers": "Saved Careers",
        "no_saved": "No saved careers yet. Go to Results and save careers you like!",
        "top_matches": "Your Top Career Matches",
        # Chatbot
        "chatbot_title": "AI Career Guidance Chatbot",
        "chatbot_sub": "Ask me anything about careers, education, salaries, UPSC, coding, medical, and more!",
        "type_message": "Type your question here...",
        "send": "Send",
        "you": "You",
        "career_ai": "Career AI",
        # Admin
        "admin_title": "Admin Analytics Panel",
        "admin_username": "Admin Username",
        "admin_password": "Admin Password",
        "login": "Login",
        "invalid_login": "Invalid credentials! (user: admin, pass: admin123)",
        "total_users": "Total Users",
        "careers_db": "Careers in DB",
        "chatbot_status": "Chatbot",
        "deployment": "Deployment",
        "user_analytics": "User Analytics",
        "users_by_edu": "Users by Education Level",
        "users_by_age": "Users by Age Group",
        "all_users": "All User Data",
        "export_csv": "Export User Data (CSV)",
        "no_users": "No users registered yet.",
        "logout": "Logout Admin",
        # Navigation
        "next": "Next →",
        "prev": "← Back",
        "navigation": "Navigation",
        "language": "Language / மொழி",
        "quick_actions": "Quick Actions",
        # Misc
        "active": "Active",
        "local_cloud": "Local / Cloud",
        "age_label": "Age",
        "education_label": "Education",
        "interests_label": "Interests",
        "skills_label": "Skills",
        "section_explore": "🧭 What is Career Compass AI?",
        "section_who": "🎓 Who is this for?",
        "section_careers": "🌟 1000+ Career Paths",
        "section_howto": "🗺️ How to use this platform?",
        "section_chatbot": "🤖 AI Chatbot",
        "section_trends": "📊 Career Trends 2024-2030",
    },
    "ta": {
        # App
        "app_title": "🧭 கரியர் கம்பாஸ் AI",
        "app_subtitle": "உங்கள் AI-சக்தி வாய்ந்த தொழில் ஆலோசனை தளம்",
        "ai_career_guide": "AI தொழில் வழிகாட்டி",
        # Nav
        "home": "முகப்பு", "register": "பதிவு செய்யுங்கள்", "quiz": "தொழில் வினாடி வினா",
        "results": "தொழில் முடிவுகள்", "roadmap": "வழிகாட்டி", "dashboard": "டாஷ்போர்டு",
        "admin": "நிர்வாக குழு", "chatbot": "AI சாட்போட்",
        # Home
        "welcome": "கரியர் கம்பாஸ் AI-க்கு வரவேற்கிறோம்",
        "welcome_sub": "AI வழிகாட்டுதலுடன் உங்கள் சரியான தொழில் பாதையை கண்டறியுங்கள்",
        "explore_careers": "1000+ தொழில்களை ஆராயுங்கள்",
        "start_journey": "உங்கள் பயணத்தை தொடங்குங்கள்",
        "platform_stats": "தள புள்ளிவிவரங்கள்",
        "career_paths": "தொழில் பாதைகள்",
        "users_registered": "பதிவு செய்த பயனர்கள்",
        "education_coverage": "கல்வி வகைகள்",
        "languages": "மொழிகள்",
        "all_levels": "அனைத்து நிலைகள்",
        "explore_platform": "கரியர் கம்பாஸ் AI-ஐ ஆராயுங்கள்",
        "click_expand": "எந்த பிரிவையும் கிளிக் செய்து விரிவாகப் பாருங்கள்!",
        "quick_questions": "விரைவு கேள்விகள்",
        "clear_chat": "அரட்டையை அழிக்கவும்",
        # Register
        "name": "முழு பெயர்",
        "age": "வயது",
        "education": "கல்வி நிலை",
        "interests": "ஆர்வங்கள் (பொருந்துவதை தேர்ந்தெடுக்கவும்)",
        "skills": "திறன்கள் (பொருந்துவதை தேர்ந்தெடுக்கவும்)",
        "free_text": "உங்களை உங்கள் சொந்த வார்த்தைகளில் விவரிக்கவும்",
        "free_text_placeholder": "எ.கா. நான் வரைபடம் வரைவதை விரும்புகிறேன், திரைப்பட துறையில் பணியாற்ற விரும்புகிறேன். கணிதத்திலும் திறமையானவன்...",
        "submit": "சமர்ப்பித்து AI பரிந்துரைகளைப் பெறுங்கள்",
        "enter_name": "உங்கள் பெயரை உள்ளிடவும்!",
        "analyzing": "AI உங்கள் சுயவிவரத்தை பகுப்பாய்கிறது...",
        "profile_saved": "சுயவிவரம் சேமிக்கப்பட்டது! உங்களுக்கு {n} தொழில் பொருத்தங்கள் கண்டறியப்பட்டன!",
        # Quiz
        "quiz_title": "தொழில் கண்டறிதல் வினாடி வினா",
        "quiz_sub": "உங்கள் சிறந்த தொழிலை கண்டறிய 8 கேள்விகளுக்கு பதிலளிக்கவும்",
        "question_of": "கேள்வி {i} / {total}",
        "quiz_complete": "வினாடி வினா முடிந்தது! {n} கேள்விகளுக்கு பதிலளிக்கப்பட்டது.",
        "quiz_done_msg": "உங்கள் வினாடி வினா பதில்கள் தொழில் பொருத்தத்தில் சேர்க்கப்பட்டுள்ளன. முடிவுகளைப் பார்க்க பதிவு செய்யுங்கள்!",
        "retake_quiz": "மீண்டும் வினாடி வினா எடுக்கவும்",
        "register_profile": "சுயவிவரம் பதிவு செய்யவும்",
        # Results
        "recommended": "உங்களுக்கு பரிந்துரைக்கப்பட்ட தொழில்கள்",
        "showing_matches": "{name} க்கு {n} தொழில் பொருத்தங்கள் காட்டப்படுகின்றன",
        "filter_category": "வகையால் வடிகட்டுக",
        "sort_by": "வரிசைப்படுத்து",
        "match_score": "பொருத்தம் மதிப்பெண்",
        "salary": "சம்பளம்",
        "demand": "தேவை",
        "match": "பொருத்தம்",
        "download_pdf": "தொழில் வழிகாட்டி PDF பதிவிறக்கம்",
        "generate_pdf": "தொழில் வழிகாட்டி PDF உருவாக்கி பதிவிறக்கவும்",
        "download_pdf_btn": "PDF பதிவிறக்கம்",
        "download_txt_btn": "அறிக்கை பதிவிறக்கம் (TXT)",
        "install_fpdf": "குறிப்பு: நல்ல PDF-க்கு pip install fpdf2 இயக்கவும்.",
        "no_recs": "இன்னும் பரிந்துரைகள் இல்லை! முதலில் பதிவு அல்லது வினாடி வினாவை முடிக்கவும்.",
        "save_career": "தொழிலை சேமிக்கவும்",
        "saved": "சேமிக்கப்பட்டது!",
        # Roadmap
        "steps": "வெற்றிக்கான படிகள்",
        "skills_needed": "தேவையான திறன்கள்",
        "salary_range": "சம்பள வரம்பு (INR/ஆண்டு)",
        "job_demand": "வேலை தேவை",
        "category": "வகை",
        "education_needed": "குறைந்தபட்ச கல்வி",
        "career_roadmap": "தொழில் வழிகாட்டி",
        "roadmap_details": "வழிகாட்டி விவரங்கள்",
        "skills_radar": "திறன்கள் ராடார்",
        "no_career_selected": "தொழில் தேர்ந்தெடுக்கப்படவில்லை. முடிவுகள் பக்கத்திற்கு சென்று வழிகாட்டியை கிளிக் செய்யவும்.",
        "go_results": "முடிவுகளுக்கு செல்லவும்",
        "download_this_roadmap": "இந்த தொழில் வழிகாட்டியை PDF-ஆக பதிவிறக்கவும்",
        # Dashboard
        "dashboard_title": "என் டாஷ்போர்டு",
        "profile": "சுயவிவரம்",
        "profile_completion": "சுயவிவர முழுமை",
        "complete_profile": "டாஷ்போர்டைப் பார்க்க முதலில் சுயவிவரத்தை நிரப்பவும்!",
        "register_now": "இப்போதே பதிவு செய்யுங்கள்",
        "badges": "உங்கள் பதக்கங்கள்",
        "earn_badges": "பதக்கங்களைப் பெற சுயவிவரம் மற்றும் வினாடி வினாவை முடிக்கவும்!",
        "saved_careers": "சேமித்த தொழில்கள்",
        "no_saved": "இன்னும் தொழில்கள் சேமிக்கப்படவில்லை. முடிவுகளில் போய் பிடித்த தொழில்களை சேமிக்கவும்!",
        "top_matches": "உங்கள் சிறந்த தொழில் பொருத்தங்கள்",
        # Chatbot
        "chatbot_title": "AI தொழில் வழிகாட்டி சாட்போட்",
        "chatbot_sub": "தொழில், கல்வி, சம்பளம், UPSC, கோடிங், மருத்துவம் பற்றி கேளுங்கள்!",
        "type_message": "உங்கள் கேள்வியை இங்கே தட்டச்சு செய்யுங்கள்...",
        "send": "அனுப்பு",
        "you": "நீங்கள்",
        "career_ai": "தொழில் AI",
        # Admin
        "admin_title": "நிர்வாக பகுப்பாய்வு குழு",
        "admin_username": "நிர்வாக பயனர்பெயர்",
        "admin_password": "நிர்வாக கடவுச்சொல்",
        "login": "உள்நுழைவு",
        "invalid_login": "தவறான நற்சான்றிதழ்கள்! (பயனர்: admin, கடவுச்சொல்: admin123)",
        "total_users": "மொத்த பயனர்கள்",
        "careers_db": "DB-ல் தொழில்கள்",
        "chatbot_status": "சாட்போட்",
        "deployment": "வரிசைப்படுத்தல்",
        "user_analytics": "பயனர் பகுப்பாய்வு",
        "users_by_edu": "கல்வி நிலை வாரியான பயனர்கள்",
        "users_by_age": "வயது குழு வாரியான பயனர்கள்",
        "all_users": "அனைத்து பயனர் தரவு",
        "export_csv": "பயனர் தரவை CSV-ஆக ஏற்றுமதி செய்யுங்கள்",
        "no_users": "இன்னும் பயனர்கள் பதிவு செய்யவில்லை.",
        "logout": "நிர்வாகியாக வெளியேறு",
        # Navigation
        "next": "அடுத்து →",
        "prev": "← பின்னால்",
        "navigation": "வழிசெலுத்தல்",
        "language": "மொழி / Language",
        "quick_actions": "விரைவு செயல்கள்",
        # Misc
        "active": "செயலில்",
        "local_cloud": "உள்ளூர் / கிளவுட்",
        "age_label": "வயது",
        "education_label": "கல்வி",
        "interests_label": "ஆர்வங்கள்",
        "skills_label": "திறன்கள்",
        "section_explore": "🧭 கரியர் கம்பாஸ் AI என்றால் என்ன?",
        "section_who": "🎓 இது யாருக்கானது?",
        "section_careers": "🌟 1000+ தொழில் பாதைகள்",
        "section_howto": "🗺️ இந்த தளத்தை எப்படி பயன்படுத்துவது?",
        "section_chatbot": "🤖 AI சாட்போட்",
        "section_trends": "📊 தொழில் போக்குகள் 2024-2030",
    }
}

def T(key, **kwargs):
    lang = st.session_state.get("lang", "en")
    val = TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)
    if kwargs:
        try:
            val = val.format(**kwargs)
        except Exception:
            pass
    return val

# ══════════════════════════════════════════════════════════════════════════════
#  LOCALIZED CONTENT - Education options, Interest options, Skill options
# ══════════════════════════════════════════════════════════════════════════════
EDU_OPTIONS = {
    "en": [
        "School Dropout / No Formal Education",
        "Class 8 / Middle School",
        "Class 10 (SSLC/Matric)",
        "Class 12 (HSC / Plus Two)",
        "ITI / Vocational Training",
        "Diploma (Polytechnic)",
        "Bachelor's Degree (B.A/B.Sc/B.Com)",
        "B.E / B.Tech (Engineering)",
        "MBBS / BDS / BPT (Medical)",
        "BCA / MCA (Computer Applications)",
        "MBA / PGDM (Management)",
        "Master's Degree (M.A/M.Sc/M.Com)",
        "M.E / M.Tech (Engineering PG)",
        "MD / MS (Medical PG)",
        "LLB / LLM (Law)",
        "CA / CMA / CS (Professional)",
        "PhD / Doctorate",
        "Post-Doctoral Research",
    ],
    "ta": [
        "பள்ளி இடைவிலகல் / முறையான கல்வி இல்லை",
        "8ஆம் வகுப்பு / நடு நிலை பள்ளி",
        "10ஆம் வகுப்பு (SSLC/மெட்ரிக்)",
        "12ஆம் வகுப்பு (HSC / பிளஸ் டூ)",
        "ITI / தொழிற்பயிற்சி",
        "டிப்ளோமா (பாலிடெக்னிக்)",
        "இளநிலை பட்டம் (B.A/B.Sc/B.Com)",
        "B.E / B.Tech (பொறியியல்)",
        "MBBS / BDS / BPT (மருத்துவம்)",
        "BCA / MCA (கணினி பயன்பாடுகள்)",
        "MBA / PGDM (மேலாண்மை)",
        "முதுநிலை பட்டம் (M.A/M.Sc/M.Com)",
        "M.E / M.Tech (பொறியியல் PG)",
        "MD / MS (மருத்துவ PG)",
        "LLB / LLM (சட்டம்)",
        "CA / CMA / CS (தொழில்முறை)",
        "PhD / முனைவர் பட்டம்",
        "முனைவர் பட்டத்திற்கு பிந்தைய ஆராய்ச்சி",
    ]
}

INTEREST_OPTIONS = {
    "en": [
        "Technology & Computers","Medicine & Healthcare","Engineering & Manufacturing",
        "Creative Arts & Design","Business & Management","Science & Research",
        "Government & Public Service","Teaching & Education","Law & Justice",
        "Agriculture & Environment","Sports & Fitness","Media & Journalism",
        "Hospitality & Tourism","Social Work & NGO","Finance & Investment",
        "Music & Performing Arts","Gaming & Animation","Fashion & Lifestyle",
        "Space & Astronomy","Cybersecurity","Entrepreneurship","Writing & Literature",
    ],
    "ta": [
        "தொழில்நுட்பம் & கணினிகள்","மருத்துவம் & சுகாதாரம்","பொறியியல் & உற்பத்தி",
        "படைப்பு கலை & வடிவமைப்பு","வணிகம் & மேலாண்மை","அறிவியல் & ஆராய்ச்சி",
        "அரசு & பொது சேவை","கற்பித்தல் & கல்வி","சட்டம் & நீதி",
        "விவசாயம் & சுற்றுச்சூழல்","விளையாட்டு & உடற்பயிற்சி","ஊடகம் & பத்திரிகை",
        "விருந்தோம்பல் & சுற்றுலா","சமூக பணி & NGO","நிதி & முதலீடு",
        "இசை & நேரடி கலை","கேமிங் & அனிமேஷன்","ஃபேஷன் & வாழ்க்கை முறை",
        "விண்வெளி & வானியல்","சைபர் பாதுகாப்பு","தொழில்முனைவு","எழுத்து & இலக்கியம்",
    ]
}

SKILL_OPTIONS = {
    "en": [
        "Programming / Coding","Mathematics / Statistics","Communication (English)",
        "Communication (Tamil)","Drawing / Design","Music / Performing",
        "Leadership / Management","Research & Analysis","Physical Fitness",
        "Sales & Negotiation","Cooking / Culinary","Mechanical / Hands-on work",
        "Teaching / Training","Medical / Caregiving","Problem Solving",
        "Creative Thinking","Data Analysis","Social Media","Writing / Content",
        "Language Skills","Customer Service","Project Management",
    ],
    "ta": [
        "நிரலாக்கம் / கோடிங்","கணிதம் / புள்ளியியல்","தகவல்தொடர்பு (ஆங்கிலம்)",
        "தகவல்தொடர்பு (தமிழ்)","வரைதல் / வடிவமைப்பு","இசை / நேரடி கலை",
        "தலைமை / மேலாண்மை","ஆராய்ச்சி & பகுப்பாய்வு","உடல் தகுதி",
        "விற்பனை & பேச்சுவார்த்தை","சமையல் / சமையல் கலை","இயந்திர / கையாளுதல் பணி",
        "கற்பித்தல் / பயிற்சி","மருத்துவ / பராமரிப்பு","சிக்கல் தீர்வு",
        "படைப்பாற்றல் சிந்தனை","தரவு பகுப்பாய்வு","சமூக ஊடகம்","எழுத்து / உள்ளடக்கம்",
        "மொழி திறன்","வாடிக்கையாளர் சேவை","திட்ட மேலாண்மை",
    ]
}

HOME_SECTIONS = {
    "en": {
        "section_explore": {
            "text": "Career Compass AI is India's most comprehensive AI-powered career counseling platform, designed for everyone — from school dropouts to PhD holders.",
            "children": {
                "📊 How does the AI work?": {
                    "text": "Our engine uses Rule-Based AI combined with TF-IDF NLP to match your unique profile — education, skills, interests, and personality — against 1000+ real careers.",
                    "children": {
                        "🔬 What is TF-IDF?": {
                            "text": "TF-IDF (Term Frequency-Inverse Document Frequency) is a mathematical technique that weighs how important your keywords are relative to a career description, giving highly accurate matches."
                        }
                    }
                },
                "🌐 Is it free?": {
                    "text": "Yes! The core platform is completely free. Premium features like mentor connect and advanced analytics will be available as future scope."
                }
            }
        },
        "section_who": {
            "text": "Career Compass AI serves ALL education levels: school dropouts, 10th/12th pass, diploma holders, degree graduates, and PhD scholars — across every field.",
            "children": {
                "👨‍🎓 School Dropout": {
                    "text": "Don't worry! Trades (ITI), Sales, Freelancing, Real Estate, Content Creation, Entrepreneurship — all are excellent paths. Skills matter more than degrees today!",
                    "children": {
                        "💡 Top careers for dropouts": {
                            "text": "Electrician (ITI) | Plumber | Automobile Mechanic | Content Creator | Salesperson | Real Estate Agent | Entrepreneur | Delivery & Logistics"
                        }
                    }
                },
                "👩‍💻 Diploma Holder": {
                    "text": "Software Developer, Digital Marketer, Hotel Management, Fashion Design, Nursing, Automobile Technician, and hundreds more are accessible with a diploma.",
                },
                "👨‍🔬 Degree Graduate": {
                    "text": "Engineering, Medicine, Law, Management, Science, Architecture, CA, and government services — the world is yours!"
                },
                "👩‍🏫 PhD Scholar": {
                    "text": "Research Scientist, Professor, Principal Scientist, Policy Advisor, International Organizations, Senior R&D roles, and patents/innovations."
                }
            }
        },
        "section_careers": {
            "text": "We cover Technology, Medical, Engineering, Creative Arts, Business, Government, Science, Agriculture, Sports, Law, Social Work, Trades, Finance, Hospitality, and much more!",
            "children": {
                "💻 Technology Careers": {
                    "text": "Software Engineer, Data Scientist, AI/ML Engineer, Cybersecurity Analyst, Cloud Architect, DevOps Engineer, Blockchain Developer, Game Developer, UI/UX Designer, and 50+ more.",
                },
                "🏥 Medical & Health Careers": {
                    "text": "Doctor (MBBS), Nurse, Pharmacist, Dentist, Physiotherapist, Radiologist, Psychiatrist, Cardiologist, Neurologist, and 30+ healthcare specializations.",
                },
                "🎨 Creative Arts": {
                    "text": "Graphic Designer, Animator, Fashion Designer, Interior Designer, Filmmaker, Game Artist, Motion Designer, Illustrator, Photographer, and more."
                },
                "⚖️ Government & Civil Services": {
                    "text": "IAS, IPS, IFS, IRS, State PSC, Police, Defence (Army/Navy/Air Force), Judiciary, Banking (RBI/SBI), Railway, and 50+ govt career tracks."
                }
            }
        },
        "section_howto": {
            "text": "Step 1: Register profile → Step 2: Take Career Quiz → Step 3: Get AI recommendations → Step 4: Explore roadmaps → Step 5: Download PDF career plan!",
            "children": {
                "📝 Register": {
                    "text": "Enter your name, age, education level, interests, and skills. The more detail you give, the better your matches!"
                },
                "🎯 Career Quiz": {
                    "text": "Answer 8 smart questions that reveal your personality, work style, and values. Each answer auto-advances to the next question!"
                },
                "✨ AI Results": {
                    "text": "See your top career matches ranked by percentage. Each career shows salary, demand, education needed, and a full roadmap."
                },
                "📥 PDF Download": {
                    "text": "Download your personalized Career Roadmap PDF to review offline, share with family, or show to a counselor."
                }
            }
        },
        "section_chatbot": {
            "text": "Our AI chatbot answers questions about any career, education path, salary, UPSC preparation, coding, medical courses — in both English and Tamil!",
        },
        "section_trends": {
            "text": "Fastest growing careers in India: AI/ML Engineer, Data Scientist, Cybersecurity Analyst, EV Engineer, Renewable Energy Expert, Digital Health Specialist, Content Creator.",
            "children": {
                "🔥 Most In-Demand Skills": {
                    "text": "Python, Data Analysis, Machine Learning, Cloud Computing (AWS/Azure), Digital Marketing, Prompt Engineering, Cybersecurity, Financial Modeling, UX Design.",
                    "children": {
                        "📚 Free Learning Resources": {
                            "text": "Coursera (free audit), edX, NPTEL (IIT courses), YouTube (FreeCodeCamp, CS50), Khan Academy, Google Digital Garage, LinkedIn Learning (free trial)."
                        }
                    }
                },
                "💰 Highest Paying Sectors": {
                    "text": "1. Technology (Rs.8L-50L+) | 2. Investment Banking (Rs.12L-60L+) | 3. Medicine (Rs.8L-60L+) | 4. Aviation (Rs.15L-80L+) | 5. Law (Rs.3L-50L+)"
                }
            }
        }
    },
    "ta": {
        "section_explore": {
            "text": "கரியர் கம்பாஸ் AI இந்தியாவின் மிகவும் விரிவான AI-சக்தி வாய்ந்த தொழில் ஆலோசனை தளமாகும். பள்ளி இடைவிலகியவர்கள் முதல் PhD வரை அனைவருக்கும் உதவுகிறது.",
            "children": {
                "📊 AI எப்படி வேலை செய்கிறது?": {
                    "text": "எங்கள் AI Rule-Based Logic மற்றும் TF-IDF NLP தொழில்நுட்பத்தை பயன்படுத்தி உங்கள் கல்வி, திறன்கள், ஆர்வங்கள் மற்றும் ஆளுமையை 1000+ தொழில்களுடன் பொருத்துகிறது.",
                    "children": {
                        "🔬 TF-IDF என்றால் என்ன?": {
                            "text": "TF-IDF என்பது உங்கள் முக்கிய வார்த்தைகள் ஒரு தொழில் விளக்கத்திற்கு எவ்வளவு முக்கியமானவை என்பதை அளவிடும் கணித நுட்பம். இது மிகவும் துல்லியமான பொருத்தங்களை அளிக்கிறது."
                        }
                    }
                },
                "🌐 இது இலவசமா?": {
                    "text": "ஆம்! முக்கிய தளம் முற்றிலும் இலவசமாகும். மேம்பட்ட அம்சங்கள் எதிர்காலத்தில் கிடைக்கும்."
                }
            }
        },
        "section_who": {
            "text": "கரியர் கம்பாஸ் AI அனைத்து கல்வி நிலைகளுக்கும் உதவுகிறது: பள்ளி இடைவிலகியவர்கள், 10வது/12வது தேர்ச்சி பெற்றவர்கள், டிப்ளோமா, பட்டதாரிகள், PhD அறிஞர்கள்.",
            "children": {
                "👨‍🎓 பள்ளி இடைவிலகியவர்": {
                    "text": "கவலைப்படாதீர்கள்! ITI தொழில்பயிற்சி, விற்பனை, ஃப்ரீலான்சிங், ரியல் எஸ்டேட், உள்ளடக்க உருவாக்கம், தொழில்முனைவு — அனைத்தும் சிறந்த வழிகள்!",
                    "children": {
                        "💡 இடைவிலகியவர்களுக்கான சிறந்த தொழில்கள்": {
                            "text": "மின்சார தொழிலாளி (ITI) | குழாய் பணி | வாகன பழுதுபார்ப்பு | உள்ளடக்க படைப்பாளர் | விற்பனையாளர் | ரியல் எஸ்டேட் | தொழில்முனைவோர்"
                        }
                    }
                },
                "👩‍💻 டிப்ளோமா வைத்திருப்பவர்": {
                    "text": "மென்பொருள் டெவலப்பர், டிஜிட்டல் மார்க்கெட்டிங், ஹோட்டல் மேலாண்மை, நர்சிங், வாகன தொழில்நுட்பவியலாளர் மற்றும் நூற்றுக்கணக்கான தொழில்கள்.",
                },
                "👨‍🔬 பட்டதாரி": {
                    "text": "பொறியியல், மருத்துவம், சட்டம், மேலாண்மை, அறிவியல், கட்டிடக்கலை, CA, அரசு சேவைகள் — உலகமே உங்களுடையது!"
                },
                "👩‍🏫 PhD அறிஞர்": {
                    "text": "ஆராய்ச்சி விஞ்ஞானி, பேராசிரியர், சீனியர் R&D பாத்திரங்கள், கொள்கை ஆலோசகர், சர்வதேச நிறுவனங்கள்."
                }
            }
        },
        "section_careers": {
            "text": "தொழில்நுட்பம், மருத்துவம், பொறியியல், படைப்பு கலை, வணிகம், அரசு, அறிவியல், விவசாயம், விளையாட்டு, சட்டம், சமூக பணி மற்றும் பலவற்றை நாங்கள் உள்ளடக்குகிறோம்!",
            "children": {
                "💻 தொழில்நுட்ப தொழில்கள்": {
                    "text": "மென்பொருள் பொறியாளர், தரவு விஞ்ஞானி, AI/ML பொறியாளர், சைபர் பாதுகாப்பு ஆய்வாளர், கிளவுட் ஆர்கிடெக்ட், DevOps பொறியாளர், UI/UX டிசைனர் மற்றும் 50+ தொழில்கள்.",
                },
                "🏥 மருத்துவ & சுகாதார தொழில்கள்": {
                    "text": "மருத்துவர் (MBBS), செவிலியர், மருந்தாளர், பல் மருத்துவர், இயற்கை சிகிச்சையாளர், கதிரியக்க நிபுணர், மனநல மருத்துவர் மற்றும் 30+ சுகாதார நிபுணர்கள்.",
                },
                "🎨 படைப்பு கலைகள்": {
                    "text": "வரைகலை வடிவமைப்பாளர், அனிமேட்டர், ஃபேஷன் டிசைனர், உட்புற வடிவமைப்பாளர், திரைப்பட இயக்குனர், ஒளிப்படக்காரர் மற்றும் பலர்."
                },
                "⚖️ அரசு & சிவில் சேவைகள்": {
                    "text": "IAS, IPS, IFS, IRS, மாநில PSC, காவல்துறை, பாதுகாப்பு படை (ஆர்மி/நேவி/விமானப்படை), நீதித்துறை, வங்கி (RBI/SBI), ரயில்வே மற்றும் 50+ அரசு தொழில்கள்."
                }
            }
        },
        "section_howto": {
            "text": "படி 1: சுயவிவரம் பதிவு → படி 2: வினாடி வினா → படி 3: AI பரிந்துரைகள் → படி 4: வழிகாட்டிகளை ஆராயுங்கள் → படி 5: PDF பதிவிறக்கம்!",
            "children": {
                "📝 பதிவு செய்யுங்கள்": {
                    "text": "பெயர், வயது, கல்வி நிலை, ஆர்வங்கள், திறன்கள் உள்ளிடவும். அதிக விவரங்கள் கொடுக்க அதிக பொருத்தங்கள் கிடைக்கும்!"
                },
                "🎯 தொழில் வினாடி வினா": {
                    "text": "8 கேள்விகளுக்கு பதிலளிக்கவும். ஒவ்வொரு பதிலும் தானாக அடுத்த கேள்விக்கு செல்லும்!"
                },
                "✨ AI முடிவுகள்": {
                    "text": "சதவீதம் வாரியாக தரவரிசைப்படுத்தப்பட்ட தொழில் பொருத்தங்களைப் பாருங்கள். ஒவ்வொரு தொழிலும் சம்பளம், தேவை, கல்வி மற்றும் முழு வழிகாட்டியை காட்டும்."
                },
                "📥 PDF பதிவிறக்கம்": {
                    "text": "உங்கள் தனிப்பட்ட தொழில் வழிகாட்டி PDF-ஐ பதிவிறக்கி, குடும்பத்தினருடன் பகிரலாம் அல்லது ஆலோசகரிடம் காட்டலாம்."
                }
            }
        },
        "section_chatbot": {
            "text": "எங்கள் AI சாட்போட் எந்த தொழில், கல்வி பாதை, சம்பளம், UPSC தயாரிப்பு, கோடிங், மருத்துவம் — தமிழ் மற்றும் ஆங்கிலம் இரண்டிலும் பதிலளிக்கும்!",
        },
        "section_trends": {
            "text": "இந்தியாவில் வேகமாக வளரும் தொழில்கள்: AI/ML பொறியாளர், தரவு விஞ்ஞானி, சைபர் பாதுகாப்பு ஆய்வாளர், EV பொறியாளர், புதுப்பிக்கத்தக்க ஆற்றல் நிபுணர், உள்ளடக்க படைப்பாளர்.",
            "children": {
                "🔥 மிகவும் தேவையான திறன்கள்": {
                    "text": "Python, தரவு பகுப்பாய்வு, Machine Learning, கிளவுட் கம்ப்யூட்டிங் (AWS/Azure), டிஜிட்டல் மார்க்கெட்டிங், Prompt Engineering, சைபர் பாதுகாப்பு, UX டிசைன்.",
                    "children": {
                        "📚 இலவச கற்றல் வளங்கள்": {
                            "text": "Coursera (இலவச audit), edX, NPTEL (IIT பாடங்கள்), YouTube (FreeCodeCamp, CS50), Khan Academy, Google Digital Garage, LinkedIn Learning."
                        }
                    }
                },
                "💰 அதிகம் சம்பளம் கிடைக்கும் துறைகள்": {
                    "text": "1. தொழில்நுட்பம் (Rs.8L-50L+) | 2. முதலீட்டு வங்கி (Rs.12L-60L+) | 3. மருத்துவம் (Rs.8L-60L+) | 4. விமானம் (Rs.15L-80L+) | 5. சட்டம் (Rs.3L-50L+)"
                }
            }
        }
    }
}

QUIZ_QUESTIONS = {
    "en": [
        {
            "q": "What type of activity energizes you most?",
            "options": ["Building/Coding things","Helping & Caring for people","Creating art/music/design","Analyzing data & solving puzzles"],
            "map": ["technology coding programming","health medicine caring biology","creative art design music","data analysis math research"],
        },
        {
            "q": "Which school subject did you enjoy the most?",
            "options": ["Maths & Computer Science","Biology & Chemistry","Arts & Literature","History & Social Science"],
            "map": ["math coding science","biology chemistry medicine","art creative writing literature","history social government law"],
        },
        {
            "q": "How do you prefer to work?",
            "options": ["Alone / with computers","In a team supporting others","Creatively / independently","Outdoors / physically active"],
            "map": ["individual technical","teamwork helping communication","creative independent","outdoor physical sports farming"],
        },
        {
            "q": "What motivates you most at work?",
            "options": ["High salary & growth","Making a difference in society","Fame & recognition","Adventure & challenge"],
            "map": ["technology business finance","social work government medicine","media creative content","sports defence adventure"],
        },
        {
            "q": "Which best describes your personality?",
            "options": ["Analytical & Logical","Empathetic & Caring","Imaginative & Expressive","Leader & Organizer"],
            "map": ["data science research engineering","counseling nursing social work","art design music writing","management business entrepreneurship"],
        },
        {
            "q": "Which environment do you see yourself in?",
            "options": ["Office / remote work","Hospital / clinic / field","Studio / workshop","Government office / court"],
            "map": ["technology business analytics","medical health physiotherapy","creative media hospitality","government law civil services"],
        },
        {
            "q": "How comfortable are you with technology?",
            "options": ["I love coding / building apps","I use tech tools but don't code","I prefer non-tech creative work","I work hands-on with physical things"],
            "map": ["programming software development","digital marketing data business","design art music content","trade mechanical automobile plumbing"],
        },
        {
            "q": "What is your highest aspiration?",
            "options": ["Launch a startup / become rich","Serve the nation / public service","Win awards / become famous","Discover something new / research"],
            "map": ["entrepreneur business startup finance","government ias police defence","creative media film music sports","science research phd academic"],
        },
    ],
    "ta": [
        {
            "q": "எந்த வகையான செயல்பாடு உங்களுக்கு ஆற்றலை அளிக்கிறது?",
            "options": ["கட்டுதல்/கோடிங் செய்வது","மக்களுக்கு உதவுதல் & பராமரிப்பு","கலை/இசை/வடிவமைப்பு உருவாக்குவது","தரவு பகுப்பாய்வு & புதிர்கள் தீர்ப்பது"],
            "map": ["technology coding programming","health medicine caring biology","creative art design music","data analysis math research"],
        },
        {
            "q": "பள்ளியில் எந்த பாடத்தை மிகவும் விரும்பினீர்கள்?",
            "options": ["கணிதம் & கணினி அறிவியல்","உயிரியல் & வேதியியல்","கலை & இலக்கியம்","வரலாறு & சமூக அறிவியல்"],
            "map": ["math coding science","biology chemistry medicine","art creative writing literature","history social government law"],
        },
        {
            "q": "நீங்கள் எப்படி வேலை செய்ய விரும்புகிறீர்கள்?",
            "options": ["தனியாக / கணினியுடன்","குழுவாக மற்றவர்களுக்கு ஆதரவளிக்க","படைப்பாற்றலுடன் / சுதந்திரமாக","வெளியில் / உடல் ரீதியாக"],
            "map": ["individual technical","teamwork helping communication","creative independent","outdoor physical sports farming"],
        },
        {
            "q": "வேலையில் உங்களை அதிகமாக ஊக்குவிப்பது என்ன?",
            "options": ["அதிக சம்பளம் & வளர்ச்சி","சமூகத்தில் மாற்றம் செய்வது","புகழ் & அங்கீகாரம்","சாகசம் & சவால்"],
            "map": ["technology business finance","social work government medicine","media creative content","sports defence adventure"],
        },
        {
            "q": "உங்கள் ஆளுமையை சிறந்தாக விளக்குவது எது?",
            "options": ["பகுப்பாய்வு & தர்க்கரீதியானவர்","பச்சாதாபம் & அக்கறையுள்ளவர்","கற்பனையாளர் & வெளிப்படையானவர்","தலைவர் & ஒழுங்கமைப்பாளர்"],
            "map": ["data science research engineering","counseling nursing social work","art design music writing","management business entrepreneurship"],
        },
        {
            "q": "நீங்கள் எந்த சூழலில் பணியாற்றுவீர்கள்?",
            "options": ["அலுவலகம் / தொலைதூர பணி","மருத்துவமனை / கிளினிக்","ஸ்டுடியோ / பட்டறை","அரசு அலுவலகம் / நீதிமன்றம்"],
            "map": ["technology business analytics","medical health physiotherapy","creative media hospitality","government law civil services"],
        },
        {
            "q": "தொழில்நுட்பத்தில் நீங்கள் எவ்வளவு வசதியாக இருக்கிறீர்கள்?",
            "options": ["கோடிங் / Apps உருவாக்குவதை விரும்புகிறேன்","Tech கருவிகளை பயன்படுத்துகிறேன் ஆனால் கோட் எழுதுவதில்லை","Tech அல்லாத படைப்பு பணியை விரும்புகிறேன்","உடல் ரீதியான கையாளுதல் பணி செய்கிறேன்"],
            "map": ["programming software development","digital marketing data business","design art music content","trade mechanical automobile plumbing"],
        },
        {
            "q": "உங்கள் மிகப்பெரிய லட்சியம் என்ன?",
            "options": ["Startup தொடங்குவது / பணக்காரர் ஆவது","தேசத்திற்கு சேவை செய்வது","விருதுகள் வெல்வது / புகழ் பெறுவது","புதியதை கண்டறிவது / ஆராய்ச்சி"],
            "map": ["entrepreneur business startup finance","government ias police defence","creative media film music sports","science research phd academic"],
        },
    ]
}

CHATBOT_RESPONSES = {
    "en": [
        (["hello","hi","hey"], "Hello! 👋 I'm your Career Compass AI assistant. Ask me about careers, education paths, skills, or salary!"),
        (["salary","pay","earn","money"], "Salaries vary widely! Tech roles: Rs.6L-50L/yr; Medical: Rs.3L-60L/yr; Government: Rs.4L-25L/yr. Use our recommendation engine for specific careers!"),
        (["best career","top career","highest paying"], "Top-paying careers in India: Tech MNC (Rs.20L+), Investment Banking (Rs.15L+), Medical Specialist (Rs.20L+), AI/ML Engineer (Rs.15L+), IAS Officer (Rs.8L+benefits)."),
        (["upsc","ias","civil service","government"], "UPSC path: Any degree → Clear Prelims → Mains → Interview → Training at LBSNAA. Prep time: 1-3 years. Top resources: NCERT books, The Hindu newspaper."),
        (["software","coding","programmer","developer"], "Software career path: Learn Python/Java → DSA → Build projects → Internship → Placement. Platforms: LeetCode, HackerRank, GitHub. Top companies: TCS, Infosys, Google, Amazon."),
        (["doctor","mbbs","neet","medical"], "Medical path: Clear NEET → MBBS (5.5 years) → Internship → PG (MD/MS optional). NEET prep: Physics, Chemistry, Biology from Class 11-12 NCERT."),
        (["dropout","no degree","school","10th","12th"], "Great careers without a degree: Electrician (ITI), Freelance Designer, Digital Marketer, Entrepreneur, Content Creator, Sales Executive, Real Estate Agent. Skills matter more than degrees today!"),
        (["phd","research","scientist","professor"], "PhD path: B.Sc → M.Sc → CSIR-NET/GATE → PhD (4-6 years) → Post-doc → Professor/Research Scientist. Apply to IITs, IISc, TIFR, CSIR labs."),
        (["freelance","work from home","remote"], "Freelance careers: Graphic Design (Upwork/Fiverr), Web Development, Content Writing, Data Analysis, Digital Marketing, Video Editing. Build a strong portfolio and LinkedIn profile!"),
        (["agriculture","farming","agri"], "Agriculture careers: Agricultural Scientist (ICAR), Agronomist, Food Technologist, Horticulturist, Agricultural Officer. Huge govt jobs in agriculture through state/central PSCs."),
        (["art","design","creative","drawing"], "Creative careers: Graphic Designer, UI/UX Designer, Animator, Fashion Designer, Interior Designer, Illustrator, Video Editor. Build portfolio on Behance/Dribbble."),
        (["business","mba","management"], "Business paths: BBA → MBA → Marketing/Finance/HR Manager. Or CA route for finance. Entrepreneurship is also a great option — start small, learn fast!"),
        (["abroad","foreign","international","overseas"], "International careers: Tech (US/Europe), Medicine (UK/Australia/Germany), Research (Germany/US/Canada). Check GRE/GMAT/IELTS requirements."),
    ],
    "ta": [
        (["வணக்கம்","hello","hi","hey"], "வணக்கம்! 👋 நான் உங்கள் கரியர் கம்பாஸ் AI உதவியாளர். தொழில்கள், கல்வி பாதைகள், திறன்கள் அல்லது சம்பளம் பற்றி கேளுங்கள்!"),
        (["சம்பளம்","salary","pay","earn","பணம்"], "சம்பளங்கள் மிகவும் மாறுபடும்! தொழில்நுட்ப பாத்திரங்கள்: Rs.6L-50L/ஆண்டு; மருத்துவம்: Rs.3L-60L/ஆண்டு; அரசு: Rs.4L-25L/ஆண்டு."),
        (["சிறந்த தொழில்","best career","top career"], "இந்தியாவில் அதிகம் சம்பளம் கிடைக்கும் தொழில்கள்: Tech MNC (Rs.20L+), முதலீட்டு வங்கி (Rs.15L+), மருத்துவ நிபுணர் (Rs.20L+), AI/ML பொறியாளர் (Rs.15L+), IAS (Rs.8L+)."),
        (["upsc","ias","civil service","அரசு"], "UPSC பாதை: எந்த பட்டமும் → Prelims → Mains → நேர்முகம் → LBSNAA பயிற்சி. தயாரிப்பு நேரம்: 1-3 ஆண்டுகள். NCERT புத்தகங்கள், The Hindu பத்திரிகை படிக்கவும்."),
        (["software","coding","developer","நிரல்"], "மென்பொருள் தொழில் பாதை: Python/Java கற்கவும் → DSA → Project உருவாக்கவும் → Internship → வேலை. LeetCode, HackerRank, GitHub பயன்படுத்துங்கள்."),
        (["doctor","mbbs","neet","மருத்துவர்"], "மருத்துவ பாதை: NEET தேர்ச்சி → MBBS (5.5 ஆண்டுகள்) → Internship → PG (MD/MS விருப்பம்). 11-12 NCERT Physics, Chemistry, Biology படிக்கவும்."),
        (["dropout","degree இல்லை","school","10th","12th","இடைவிலகல்"], "பட்டம் இல்லாமல் சிறந்த தொழில்கள்: மின்சார தொழிலாளி (ITI), ஃப்ரீலான்ஸ் டிசைனர், டிஜிட்டல் மார்க்கெட்டிங், தொழில்முனைவோர், உள்ளடக்க படைப்பாளர்!"),
        (["phd","ஆராய்ச்சி","scientist","professor"], "PhD பாதை: B.Sc → M.Sc → CSIR-NET/GATE → PhD (4-6 ஆண்டுகள்) → Post-doc → பேராசிரியர்/ஆராய்ச்சி விஞ்ஞானி. IIT, IISc, TIFR-ல் விண்ணப்பிக்கவும்."),
        (["freelance","work from home","remote","வீட்டில்"], "ஃப்ரீலான்ஸ் தொழில்கள்: வரைகலை வடிவமைப்பு (Upwork/Fiverr), Web Development, உள்ளடக்க எழுத்து, தரவு பகுப்பாய்வு, டிஜிட்டல் மார்க்கெட்டிங்."),
        (["agriculture","farming","விவசாயம்"], "விவசாய தொழில்கள்: விவசாய விஞ்ஞானி (ICAR), Agronomist, உணவு தொழில்நுட்பவியலாளர், Horticulturist, விவசாய அதிகாரி. மாநில/மத்திய PSC மூலம் அரசு வேலைகள்."),
        (["art","design","creative","கலை","வரைதல்"], "படைப்பு தொழில்கள்: வரைகலை வடிவமைப்பாளர், UI/UX டிசைனர், அனிமேட்டர், ஃபேஷன் டிசைனர், உட்புற வடிவமைப்பாளர். Behance/Dribbble-ல் portfolio உருவாக்குங்கள்."),
        (["business","mba","management","வணிகம்"], "வணிக பாதைகள்: BBA → MBA → Marketing/Finance/HR Manager. அல்லது CA பாதை. தொழில்முனைவு — சிறியதாக தொடங்கி வேகமாக கற்கவும்!"),
        (["abroad","foreign","international","வெளிநாடு"], "சர்வதேச தொழில்கள்: Tech (அமெரிக்கா/ஐரோப்பா), மருத்துவம் (UK/ஆஸ்திரேலியா/ஜெர்மனி), ஆராய்ச்சி (ஜெர்மனி/அமெரிக்கா/கனடா). GRE/GMAT/IELTS தேவைகளை சரிபார்க்கவும்."),
    ]
}

# ══════════════════════════════════════════════════════════════════════════════
#  DATABASE
# ══════════════════════════════════════════════════════════════════════════════
DB_PATH = "career_compass.db"

def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, age INTEGER, education TEXT,
        interests TEXT, skills TEXT, free_text TEXT,
        quiz_answers TEXT, recommended_careers TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS saved_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT, career_title TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS chat_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT, message TEXT, response TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    conn.commit(); conn.close()

init_db()

def save_user(name, age, education, interests, skills, free_text, quiz_answers, recommended):
    conn = get_db()
    conn.execute(
        "INSERT INTO users (name,age,education,interests,skills,free_text,quiz_answers,recommended_careers) VALUES (?,?,?,?,?,?,?,?)",
        (name, age, education, interests, skills, free_text,
         json.dumps(quiz_answers), json.dumps(recommended[:10]))
    )
    conn.commit(); conn.close()

def get_all_users():
    conn = get_db()
    rows = conn.execute("SELECT * FROM users ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]

def save_career(session_id, career_title):
    conn = get_db()
    conn.execute("INSERT INTO saved_careers (session_id, career_title) VALUES (?,?)", (session_id, career_title))
    conn.commit(); conn.close()

def log_chat(session_id, message, response):
    conn = get_db()
    conn.execute("INSERT INTO chat_logs (session_id,message,response) VALUES (?,?,?)", (session_id, message, response))
    conn.commit(); conn.close()

# ══════════════════════════════════════════════════════════════════════════════
#  CAREER DATABASE
# ══════════════════════════════════════════════════════════════════════════════
BASE_CAREERS = [
  {"title":"Software Engineer","cat":"Technology","edu_min":"diploma","tags":["coding","programming","software","computers","logic","math"],"salary":"6,00,000 - 30,00,000","demand":"Very High","steps":["Learn Python/Java/C++","Build projects on GitHub","Get internship","Clear coding interviews","Join tech company"],"skills_needed":["Python","Data Structures","Algorithms","Git","System Design"]},
  {"title":"Data Scientist","cat":"Technology","edu_min":"degree","tags":["data","statistics","ml","ai","math","analytics","research"],"salary":"8,00,000 - 40,00,000","demand":"Very High","steps":["Learn Python & Stats","Master ML libraries","Work on Kaggle","Build portfolio","Apply to data roles"],"skills_needed":["Python","Machine Learning","SQL","Statistics","Visualization"]},
  {"title":"AI/ML Engineer","cat":"Technology","edu_min":"degree","tags":["ai","machine learning","deep learning","neural networks","coding","math"],"salary":"10,00,000 - 50,00,000","demand":"Very High","steps":["Learn Python","Study ML/DL","TensorFlow/PyTorch","Build AI projects","Get AI role"],"skills_needed":["Python","TensorFlow","Math","ML Algorithms","Cloud"]},
  {"title":"Cybersecurity Analyst","cat":"Technology","edu_min":"diploma","tags":["security","hacking","networks","defense","ethical","coding"],"salary":"6,00,000 - 25,00,000","demand":"High","steps":["Learn Networking","Get CEH/OSCP cert","Practice on HackTheBox","Build lab","Join security team"],"skills_needed":["Linux","Networking","Penetration Testing","Python","Firewalls"]},
  {"title":"Cloud Architect","cat":"Technology","edu_min":"degree","tags":["cloud","aws","azure","devops","infrastructure","coding"],"salary":"12,00,000 - 45,00,000","demand":"Very High","steps":["Learn AWS/Azure/GCP","Get cloud certs","Build cloud projects","Work as cloud engineer","Become architect"],"skills_needed":["AWS","Terraform","Kubernetes","Networking","Linux"]},
  {"title":"Full Stack Developer","cat":"Technology","edu_min":"diploma","tags":["web","frontend","backend","coding","javascript","databases"],"salary":"5,00,000 - 25,00,000","demand":"Very High","steps":["HTML/CSS/JS basics","React or Vue","Node.js/Django","Databases (SQL/NoSQL)","Build & deploy apps"],"skills_needed":["React","Node.js","SQL","REST APIs","Git"]},
  {"title":"UI/UX Designer","cat":"Technology","edu_min":"diploma","tags":["design","ui","ux","creative","figma","user experience","art"],"salary":"4,00,000 - 20,00,000","demand":"High","steps":["Learn Figma/Adobe XD","Study UX principles","Build portfolio","Freelance projects","Join product team"],"skills_needed":["Figma","Prototyping","User Research","CSS","Design Systems"]},
  {"title":"DevOps Engineer","cat":"Technology","edu_min":"degree","tags":["devops","ci/cd","docker","kubernetes","automation","linux"],"salary":"8,00,000 - 35,00,000","demand":"High","steps":["Master Linux","Learn Docker & K8s","CI/CD pipelines","Infrastructure as code","Certify (AWS/GCP)"],"skills_needed":["Docker","Kubernetes","Jenkins","Terraform","Scripting"]},
  {"title":"Game Developer","cat":"Technology","edu_min":"diploma","tags":["gaming","unity","unreal","coding","creative","3d","animation"],"salary":"4,00,000 - 20,00,000","demand":"Medium","steps":["Learn Unity/Unreal","C# or C++","Build small games","Publish on Steam/Play","Join game studio"],"skills_needed":["Unity","C#","3D Modeling","Physics","Game Design"]},
  {"title":"Mobile App Developer","cat":"Technology","edu_min":"diploma","tags":["mobile","android","ios","apps","coding","ui"],"salary":"5,00,000 - 28,00,000","demand":"High","steps":["Learn Flutter or React Native","Build sample apps","Publish on Play Store","Get freelance clients","Join mobile team"],"skills_needed":["Flutter","Dart","Firebase","UI/UX","APIs"]},
  {"title":"Medical Doctor (MBBS)","cat":"Medical","edu_min":"degree","tags":["medicine","biology","health","patients","science","anatomy"],"salary":"8,00,000 - 60,00,000","demand":"Very High","steps":["Clear NEET","MBBS (5.5 years)","Internship","PG (optional)","Practice / hospital"],"skills_needed":["Clinical Skills","Anatomy","Pharmacology","Patient Care","Diagnosis"]},
  {"title":"Nurse","cat":"Medical","edu_min":"diploma","tags":["nursing","health","patients","care","biology","hospital"],"salary":"2,50,000 - 8,00,000","demand":"Very High","steps":["BSc/GNM Nursing","Hospital training","Register with NNC","Staff Nurse role","Specialization"],"skills_needed":["Patient Care","Medication","IV Therapy","Communication","EMR"]},
  {"title":"Pharmacist","cat":"Medical","edu_min":"degree","tags":["pharmacy","drugs","chemistry","health","biology"],"salary":"3,00,000 - 12,00,000","demand":"High","steps":["B.Pharm degree","Internship","Pharmacy license","Retail/hospital pharmacy","M.Pharm optional"],"skills_needed":["Pharmacology","Drug Interactions","Compounding","Regulations","Patient Counseling"]},
  {"title":"Physiotherapist","cat":"Medical","edu_min":"degree","tags":["physiotherapy","rehabilitation","sports","health","exercise","biology"],"salary":"3,00,000 - 12,00,000","demand":"High","steps":["BPT degree","Internship","MPT optional","Clinical practice","Private clinic"],"skills_needed":["Manual Therapy","Exercise Therapy","Electrotherapy","Patient Assessment","Rehabilitation"]},
  {"title":"Civil Engineer","cat":"Engineering","edu_min":"degree","tags":["civil","construction","buildings","design","math","structures"],"salary":"4,00,000 - 18,00,000","demand":"High","steps":["B.E./B.Tech Civil","AutoCAD","Site internship","Junior engineer","Project Manager"],"skills_needed":["AutoCAD","Structural Design","Surveying","Project Management","Material Science"]},
  {"title":"Mechanical Engineer","cat":"Engineering","edu_min":"degree","tags":["mechanical","machines","design","manufacturing","physics","math"],"salary":"4,00,000 - 18,00,000","demand":"High","steps":["B.E. Mechanical","CAD/CAM tools","Manufacturing intern","Design engineer","Senior engineer"],"skills_needed":["CAD","Thermodynamics","Manufacturing","GD&T","Simulation"]},
  {"title":"Electrical Engineer","cat":"Engineering","edu_min":"degree","tags":["electrical","circuits","power","electronics","physics"],"salary":"4,00,000 - 20,00,000","demand":"High","steps":["B.E. Electrical","PLC/SCADA training","Power sector job","Automation engineer","Management"],"skills_needed":["Circuit Design","PLC","Power Systems","AutoCAD Electrical","Testing"]},
  {"title":"Aerospace Engineer","cat":"Engineering","edu_min":"degree","tags":["aerospace","aviation","aircraft","space","physics","math"],"salary":"6,00,000 - 30,00,000","demand":"Medium","steps":["B.E. Aerospace","MATLAB/CFD","ISRO/DRDO internship","Aerodynamics role","Senior Engineer"],"skills_needed":["Aerodynamics","CFD","MATLAB","Structural Analysis","Propulsion"]},
  {"title":"Graphic Designer","cat":"Creative","edu_min":"school","tags":["design","creative","art","visual","photoshop","branding","drawing"],"salary":"2,50,000 - 12,00,000","demand":"High","steps":["Learn Adobe Suite","Build portfolio","Freelance work","Join design agency","Creative Director path"],"skills_needed":["Photoshop","Illustrator","Canva","Typography","Branding"]},
  {"title":"Video Editor","cat":"Creative","edu_min":"school","tags":["video","editing","creative","films","youtube","media","cinematography"],"salary":"2,50,000 - 12,00,000","demand":"High","steps":["Learn Premiere Pro/Final Cut","Build showreel","YouTube freelancing","Post-production studio","Senior Editor"],"skills_needed":["Premiere Pro","After Effects","Color Grading","Sound Design","Storytelling"]},
  {"title":"Fashion Designer","cat":"Creative","edu_min":"diploma","tags":["fashion","design","creative","clothing","art","style","textiles"],"salary":"3,00,000 - 20,00,000","demand":"Medium","steps":["NIFT/Fashion diploma","Sketching & patternmaking","Internship at brand","Own label or join brand","International fashion"],"skills_needed":["Sketching","Patternmaking","Textiles","CAD Fashion","Trend Forecasting"]},
  {"title":"Photographer","cat":"Creative","edu_min":"school","tags":["photography","creative","art","visual","camera","media"],"salary":"2,00,000 - 15,00,000","demand":"Medium","steps":["Learn camera basics","Photography course","Portfolio building","Freelance clients","Studio or agency"],"skills_needed":["DSLR/Mirrorless","Lightroom","Composition","Lighting","Post Processing"]},
  {"title":"Content Creator / YouTuber","cat":"Creative","edu_min":"school","tags":["content","youtube","social media","creative","video","writing","marketing"],"salary":"1,00,000 - 50,00,000","demand":"High","steps":["Choose niche","Learn video/editing","Upload consistently","Grow audience","Monetize channel"],"skills_needed":["Video Editing","SEO","Social Media","Storytelling","Analytics"]},
  {"title":"Architect","cat":"Creative","edu_min":"degree","tags":["architecture","design","buildings","creative","art","civil","space"],"salary":"4,00,000 - 20,00,000","demand":"Medium","steps":["B.Arch (5 years)","AutoCAD/Revit","Internship","Junior Architect","Own firm"],"skills_needed":["AutoCAD","Revit","Structural Knowledge","Design Thinking","Building Codes"]},
  {"title":"Business Analyst","cat":"Business","edu_min":"degree","tags":["business","analysis","management","data","strategy","excel"],"salary":"5,00,000 - 20,00,000","demand":"High","steps":["Business/IT degree","Excel/SQL/Tableau","Junior analyst role","CBAP certification","Senior BA / PM"],"skills_needed":["SQL","Excel","Requirements Gathering","BPMN","Stakeholder Management"]},
  {"title":"Marketing Manager","cat":"Business","edu_min":"degree","tags":["marketing","business","social media","advertising","sales","branding"],"salary":"5,00,000 - 25,00,000","demand":"High","steps":["Marketing degree/MBA","Digital marketing cert","Marketing executive","Manager role","CMO path"],"skills_needed":["Digital Marketing","SEO/SEM","Analytics","Brand Management","Campaign Planning"]},
  {"title":"Entrepreneur / Startup Founder","cat":"Business","edu_min":"school","tags":["business","startup","entrepreneurship","innovation","leadership","risk"],"salary":"Variable","demand":"High","steps":["Identify problem/idea","Business plan","MVP launch","Funding","Scale business"],"skills_needed":["Leadership","Sales","Financial Management","Product Development","Networking"]},
  {"title":"Chartered Accountant","cat":"Business","edu_min":"degree","tags":["accounting","finance","tax","audit","ca","business","math"],"salary":"6,00,000 - 30,00,000","demand":"High","steps":["Clear CA Foundation","CA Intermediate","Articleship","CA Final","Practice / Big 4"],"skills_needed":["Accounting","Taxation","Audit","Financial Reporting","Tally/SAP"]},
  {"title":"Product Manager","cat":"Business","edu_min":"degree","tags":["product","management","tech","strategy","business","agile"],"salary":"10,00,000 - 40,00,000","demand":"Very High","steps":["Tech/Business degree","Learn Agile/Scrum","PM role","Product certification","Senior PM / CPO"],"skills_needed":["Product Roadmap","Agile","User Research","Data Analysis","Stakeholder Management"]},
  {"title":"School Teacher","cat":"Education","edu_min":"degree","tags":["teaching","education","children","communication","subject","training"],"salary":"2,50,000 - 8,00,000","demand":"Very High","steps":["B.Ed degree","TET/CTET exam","Government/private school","Senior Teacher","Principal path"],"skills_needed":["Pedagogy","Communication","Classroom Management","Subject Knowledge","Assessment"]},
  {"title":"IAS Officer","cat":"Government","edu_min":"degree","tags":["government","civil services","upsc","ias","administration","leadership"],"salary":"8,00,000 - 25,00,000","demand":"High","steps":["Any degree","UPSC preparation","Prelims -> Mains -> Interview","IAS Training (LBSNAA)","District Collector/IAS roles"],"skills_needed":["General Knowledge","Essay Writing","Leadership","Administration","Law Basics"]},
  {"title":"Lawyer / Advocate","cat":"Law","edu_min":"degree","tags":["law","legal","court","justice","advocacy","research","communication"],"salary":"3,00,000 - 50,00,000","demand":"High","steps":["LLB (3 or 5 year)","Enroll at Bar Council","Junior advocate","Senior advocate","Judge/Corporate Counsel"],"skills_needed":["Legal Research","Drafting","Advocacy","IPC/CPC","Negotiation"]},
  {"title":"Police Officer","cat":"Government","edu_min":"degree","tags":["police","law enforcement","government","security","leadership","physical"],"salary":"4,00,000 - 15,00,000","demand":"High","steps":["Any degree","State PSC exam","Physical training","Sub-Inspector/DSP","IPS path"],"skills_needed":["Physical Fitness","IPC","Investigation","Leadership","Communication"]},
  {"title":"Research Scientist","cat":"Science","edu_min":"phd","tags":["research","science","biology","chemistry","physics","lab","academics"],"salary":"5,00,000 - 20,00,000","demand":"Medium","steps":["B.Sc -> M.Sc","PhD","Post-doc","Research position","Principal Scientist"],"skills_needed":["Research Methodology","Lab Skills","Scientific Writing","Statistics","Domain Expertise"]},
  {"title":"Agricultural Scientist","cat":"Agriculture","edu_min":"degree","tags":["agriculture","farming","science","research","food","plants","soil"],"salary":"3,00,000 - 12,00,000","demand":"High","steps":["B.Sc Agriculture","M.Sc/PhD","ICAR internship","Agricultural officer","Research scientist"],"skills_needed":["Agronomy","Soil Science","Crop Breeding","Agricultural Technology","Research"]},
  {"title":"Social Worker","cat":"Social","edu_min":"degree","tags":["social work","community","helping people","ngo","welfare","communication","empathy"],"salary":"2,50,000 - 8,00,000","demand":"High","steps":["BSW/MSW degree","Field placement","NGO/government work","Senior social worker","Policy advocacy"],"skills_needed":["Counseling","Community Organizing","Report Writing","Empathy","Project Management"]},
  {"title":"Journalist / Reporter","cat":"Media","edu_min":"degree","tags":["journalism","media","writing","news","communication","research","investigation"],"salary":"3,00,000 - 15,00,000","demand":"Medium","steps":["Mass Communication/Journalism degree","Internship at newspaper/TV","Reporter role","Senior Journalist","Editor"],"skills_needed":["Writing","Research","Interview Skills","Media Law","Multimedia"]},
  {"title":"Digital Marketing Specialist","cat":"Media","edu_min":"diploma","tags":["digital marketing","seo","social media","advertising","content","analytics","marketing"],"salary":"3,00,000 - 15,00,000","demand":"Very High","steps":["Marketing/Digital cert","Google/HubSpot certifications","Digital marketing role","Senior Specialist","Marketing Manager"],"skills_needed":["SEO","Google Ads","Social Media","Analytics","Content Marketing"]},
  {"title":"Hotel Manager","cat":"Hospitality","edu_min":"diploma","tags":["hotel","hospitality","management","tourism","food","customer service"],"salary":"4,00,000 - 18,00,000","demand":"High","steps":["Hotel Management diploma/degree","Internship at 5-star hotel","Front office/F&B role","Department Manager","General Manager"],"skills_needed":["Hospitality Operations","Customer Service","F&B Management","Revenue Management","Leadership"]},
  {"title":"Chef / Culinary Artist","cat":"Hospitality","edu_min":"diploma","tags":["cooking","food","culinary","creative","hospitality","chef","kitchen"],"salary":"2,50,000 - 20,00,000","demand":"High","steps":["Culinary diploma","Kitchen internship","Commis Chef","Chef de Partie","Head Chef/Executive Chef"],"skills_needed":["Cooking Techniques","Menu Planning","Food Safety","Kitchen Management","Creativity"]},
  {"title":"Electrician","cat":"Trades","edu_min":"school","tags":["electrical","wiring","technical","hands-on","construction","maintenance"],"salary":"2,00,000 - 8,00,000","demand":"Very High","steps":["ITI Electrician course","Apprenticeship","License","Freelance/company","Master Electrician"],"skills_needed":["Wiring","Safety","Electrical Codes","Troubleshooting","Tools"]},
  {"title":"Automobile Mechanic","cat":"Trades","edu_min":"school","tags":["cars","mechanical","repair","technical","automobile","hands-on"],"salary":"1,80,000 - 7,00,000","demand":"High","steps":["ITI Automobile","Garage apprenticeship","Mechanic job","Authorized service center","Own garage"],"skills_needed":["Engine Repair","Diagnostics","Electrical Systems","Tools","Customer Service"]},
  {"title":"Fitness Trainer / Personal Coach","cat":"Sports","edu_min":"school","tags":["fitness","gym","coaching","health","training","physical","sports"],"salary":"2,50,000 - 12,00,000","demand":"High","steps":["ACE/NSCA certification","Gym internship","Personal trainer","Own gym","Online coaching"],"skills_needed":["Exercise Science","Nutrition","Motivation","Program Design","Communication"]},
  {"title":"Commercial Pilot","cat":"Aviation","edu_min":"degree","tags":["aviation","pilot","flying","aircraft","travel","physics","adventure"],"salary":"15,00,000 - 80,00,000","demand":"High","steps":["Physics in 12th","CPL training","Hours building","Airline cadet program","Commercial pilot"],"skills_needed":["Navigation","Aviation Meteorology","Aircraft Systems","Communication","Decision Making"]},
  {"title":"Psychologist","cat":"Psychology","edu_min":"degree","tags":["psychology","mental health","counseling","research","behavior","helping"],"salary":"3,00,000 - 15,00,000","demand":"High","steps":["B.A/B.Sc Psychology","M.Sc Psychology","RCI license","Clinical practice","PhD optional"],"skills_needed":["Counseling","Psychological Testing","CBT","Research","Ethics"]},
  {"title":"Financial Analyst","cat":"Business","edu_min":"degree","tags":["finance","analysis","investment","accounting","math","excel"],"salary":"5,00,000 - 22,00,000","demand":"High","steps":["Finance/CA degree","Excel/Bloomberg","Financial modeling","Analyst role","CFA certification"],"skills_needed":["Financial Modeling","Excel","Valuation","CFA","Bloomberg"]},
  {"title":"Renewable Energy Engineer","cat":"Environment","edu_min":"degree","tags":["renewable","solar","wind","energy","engineering","environment","sustainability"],"salary":"5,00,000 - 20,00,000","demand":"High","steps":["Electrical/Mechanical degree","Solar/Wind training","Energy company","Project engineer","Senior Engineer"],"skills_needed":["Solar PV","Wind Turbines","SCADA","Power Systems","Energy Auditing"]},
  {"title":"Defence Officer","cat":"Government","edu_min":"degree","tags":["defence","military","army","navy","airforce","leadership","physical","patriot"],"salary":"6,00,000 - 20,00,000","demand":"High","steps":["NDA/CDS/AFCAT exam","Military training","Commission as officer","Senior officer","General/Admiral"],"skills_needed":["Physical Fitness","Leadership","Discipline","Tactics","Weapons Training"]},
]

EDU_LEVELS = {"school":0,"dropout":0,"diploma":1,"degree":2,"phd":3}
EDU_ORDER = ["dropout","school","diploma","degree","phd"]

def edu_level(edu_str: str) -> int:
    edu_str = edu_str.lower()
    if any(x in edu_str for x in ["phd","doctorate","research","முனைவர்"]):
        return 3
    if any(x in edu_str for x in ["degree","bachelor","b.e","b.tech","mbbs","bsc","ba","bcom","bca","llb","இளநிலை","பட்டம்"]):
        return 2
    if any(x in edu_str for x in ["diploma","iti","polytechnic","12th","hsc","plus two","டிப்ளோமா","12ஆம்"]):
        return 1
    if any(x in edu_str for x in ["10th","sslc","school","dropout","8th","10ஆம்","பள்ளி","இடைவிலகல்"]):
        return 0
    return 1

def match_careers(user_interests, user_skills, user_edu, user_free_text="", top_n=20):
    user_level = edu_level(user_edu)
    user_tokens = set((user_interests + " " + user_skills + " " + user_free_text).lower().split())
    synonym_map = {
        "coding":"programming","code":"programming","bio":"biology","maths":"math",
        "drawing":"art","paint":"creative","sing":"music","film":"cinema",
        "doctor":"medicine","nurse":"nursing","police":"law enforcement",
        "army":"defence","farm":"agriculture","cook":"culinary","teach":"teaching",
        "business":"management","law":"legal",
    }
    expanded = set(user_tokens)
    for k, v in synonym_map.items():
        if k in user_tokens:
            expanded.add(v)

    scores = []
    for c in BASE_CAREERS:
        c_level = EDU_LEVELS.get(c["edu_min"], 1)
        if c_level > user_level + 1:
            continue
        tag_hits = sum(1 for tag in c["tags"] if any(t in tag or tag in t for t in expanded))
        title_hits = sum(1 for t in expanded if t in c["title"].lower())
        edu_bonus = 2 if c_level == user_level else (1 if c_level == user_level - 1 else 0)
        score = tag_hits * 3 + title_hits * 2 + edu_bonus
        if score > 0:
            scores.append((score, c))

    if HAS_SKLEARN and user_free_text.strip():
        career_docs = [" ".join(c["tags"]) + " " + c["title"] for _, c in scores]
        if career_docs:
            try:
                vec = TfidfVectorizer(max_features=200)
                mat = vec.fit_transform(career_docs)
                user_vec = vec.transform([user_free_text])
                sims = cosine_similarity(user_vec, mat).flatten()
                scores = [(scores[i][0] + sims[i]*10, scores[i][1]) for i in range(len(scores))]
            except Exception:
                pass

    scores.sort(key=lambda x: x[0], reverse=True)
    max_s = max((s for s,_ in scores), default=1)
    return [(min(100, int(s/max_s*100)), c) for s, c in scores[:top_n]]

# ══════════════════════════════════════════════════════════════════════════════
#  PDF GENERATOR
# ══════════════════════════════════════════════════════════════════════════════
def _safe(text):
    if not isinstance(text, str):
        text = str(text)
    replacements = {
        "\u2014":"-","\u2013":"-","\u2192":"->","\u2022":"*","\u2713":"OK",
        "\u20b9":"Rs.","\u2018":"'","\u2019":"'","\u201c":'"',"\u201d":'"',
        "\u00a0":" ","\u2026":"...","\u00ae":"(R)","\u00a9":"(C)",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    cleaned = []
    for ch in text:
        cp = ord(ch)
        if cp > 0x00FF:
            cleaned.append("?")
        else:
            cleaned.append(ch)
    return "".join(cleaned)

def _txt_fallback(user_name, careers_data):
    lines = ["="*60, "  CAREER COMPASS AI - Career Roadmap", f"  For: {user_name}", f"  Date: {datetime.date.today()}", "="*60, ""]
    for i, (score, c) in enumerate(careers_data[:10], 1):
        lines.append(f"{i}. {c['title']} [{c['cat']}] | Match: {score}%")
        lines.append(f"   Salary: {c['salary']}")
        lines.append(f"   Demand: {c['demand']}")
        for j, step in enumerate(c["steps"], 1):
            lines.append(f"   Step {j}: {step}")
        lines.append("-"*60)
    return "\n".join(lines).encode("utf-8")

def generate_pdf(user_name, careers_data):
    if not HAS_FPDF:
        return _txt_fallback(user_name, careers_data), "text/plain", "txt"
    try:
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_fill_color(15, 23, 42)
        pdf.rect(0, 0, 210, 40, "F")
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 20)
        pdf.set_y(8)
        pdf.cell(0, 13, "CAREER COMPASS AI", align="C", ln=True)
        pdf.set_font("Helvetica", "", 11)
        pdf.cell(0, 9, _safe(f"Career Roadmap - {user_name}"), align="C", ln=True)
        pdf.set_font("Helvetica", "I", 9)
        pdf.set_text_color(180, 200, 230)
        pdf.cell(0, 7, _safe(f"Generated: {datetime.date.today()}"), align="C", ln=True)
        pdf.set_y(52)
        pdf.set_text_color(20, 20, 20)
        for i, (score, c) in enumerate(careers_data[:10], 1):
            pdf.set_fill_color(37, 99, 235)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(0, 9, _safe(f"  {i}. {c['title']} | {c['cat']} | Match: {score}%"), fill=True, ln=True)
            pdf.set_text_color(20, 20, 20)
            pdf.set_font("Helvetica", "", 10)
            pdf.set_fill_color(235, 245, 255)
            pdf.cell(100, 7, _safe(f"  Salary: {c['salary']}")[:55], border=0, fill=True)
            pdf.cell(90, 7, _safe(f"  Demand: {c['demand']}")[:45], border=0, fill=True, ln=True)
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(0, 7, "  Steps:", ln=True)
            pdf.set_font("Helvetica", "", 9)
            for j, step in enumerate(c["steps"], 1):
                pdf.cell(0, 6, _safe(f"    {j}. {step}")[:100], ln=True)
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(0, 7, "  Skills:", ln=True)
            pdf.set_font("Helvetica", "", 9)
            pdf.cell(0, 6, _safe("    " + ", ".join(c["skills_needed"]))[:120], ln=True)
            pdf.ln(4)
        pdf.set_fill_color(15, 23, 42)
        pdf.set_text_color(200, 220, 255)
        pdf.set_font("Helvetica", "I", 9)
        pdf.cell(0, 8, "  Generated by Career Compass AI", fill=True, ln=True)
        return bytes(pdf.output()), "application/pdf", "pdf"
    except Exception as exc:
        fallback = _txt_fallback(user_name, careers_data)
        return fallback, "text/plain", "txt"

# ══════════════════════════════════════════════════════════════════════════════
#  CHATBOT
# ══════════════════════════════════════════════════════════════════════════════
def chatbot_reply(msg: str) -> str:
    lang = st.session_state.get("lang", "en")
    responses = CHATBOT_RESPONSES.get(lang, CHATBOT_RESPONSES["en"])
    msg_l = msg.lower()
    for keywords, reply in responses:
        if any(k in msg_l for k in keywords):
            return reply
    for c in BASE_CAREERS[:20]:
        if c["title"].lower() in msg_l:
            if lang == "ta":
                return (f"**{c['title']}** (வகை: {c['cat']})\n\n"
                        f"சம்பளம்: {c['salary']}\nதேவை: {c['demand']}\n"
                        f"கல்வி: {c['edu_min'].title()}\n\n"
                        f"படிகள்: " + " -> ".join(c["steps"][:3]))
            else:
                return (f"**{c['title']}** (Category: {c['cat']})\n\n"
                        f"Salary: {c['salary']}\nDemand: {c['demand']}\n"
                        f"Education: {c['edu_min'].title()}\n\n"
                        f"Steps: " + " -> ".join(c["steps"][:3]))
    if lang == "ta":
        return ("நல்ல கேள்வி! தொழில் பாதைகள், கல்வி ஆலோசனை, சம்பளம், UPSC தயாரிப்பு, கோடிங் தொழில்கள் பற்றி கேளுங்கள். எ.கா: 'மருத்துவர் ஆவது எப்படி?', 'UPSC எப்படி தயாரிக்கவும்?'")
    return ("I can help with career paths, education advice, salary info, and more. "
            "Try asking: 'How to become a doctor?', 'Best careers for dropouts?', 'How to prepare for UPSC?'")

# ══════════════════════════════════════════════════════════════════════════════
#  3D ANIMATION CSS + ADVANCED VISUAL SYSTEM
# ══════════════════════════════════════════════════════════════════════════════
def get_3d_animations_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Noto+Sans+Tamil:wght@400;600;700&family=Rajdhani:wght@400;600;700&display=swap');

:root {
  --bg: #020818;
  --bg2: #060f24;
  --card: #0a1628;
  --border: #1a2840;
  --accent: #00d4ff;
  --accent2: #7c3aed;
  --accent3: #f59e0b;
  --green: #00ff88;
  --red: #ff4444;
  --text: #e0eeff;
  --muted: #6b8ab0;
  --glow: rgba(0,212,255,0.4);
}

*, *::before, *::after { box-sizing: border-box; }

html, body, .stApp {
  background: var(--bg) !important;
  color: var(--text) !important;
  font-family: 'Rajdhani', 'Noto Sans Tamil', sans-serif !important;
}

/* ── Deep space background ── */
.stApp::before {
  content: '';
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 80% 50% at 20% 30%, rgba(0,212,255,0.06) 0%, transparent 70%),
    radial-gradient(ellipse 60% 40% at 80% 70%, rgba(124,58,237,0.08) 0%, transparent 60%),
    radial-gradient(ellipse 40% 60% at 50% 100%, rgba(245,158,11,0.04) 0%, transparent 50%);
  animation: nebula-pulse 20s ease-in-out infinite alternate;
}
@keyframes nebula-pulse {
  0% { opacity: 0.5; transform: scale(1) rotate(0deg); }
  100% { opacity: 1; transform: scale(1.08) rotate(2deg); }
}

/* ── 3D SPINNING COMPASS (Hero) ── */
.compass-scene {
  display: flex; justify-content: center; align-items: center;
  height: 220px; perspective: 800px; margin: 1.5rem 0;
}
.compass-3d-wrap {
  position: relative; width: 180px; height: 180px;
  transform-style: preserve-3d;
  animation: compass-rotate 12s linear infinite;
}
@keyframes compass-rotate {
  0%   { transform: rotateY(0deg) rotateX(20deg); }
  50%  { transform: rotateY(180deg) rotateX(-10deg); }
  100% { transform: rotateY(360deg) rotateX(20deg); }
}
.compass-ring {
  position: absolute; border-radius: 50%;
  border: 3px solid transparent;
  animation: ring-glow 3s ease-in-out infinite alternate;
}
.compass-ring-outer {
  inset: 0;
  border-color: var(--accent);
  box-shadow: 0 0 30px var(--accent), inset 0 0 30px rgba(0,212,255,0.1);
  animation: ring-outer 8s linear infinite;
}
.compass-ring-mid {
  inset: 20px;
  border-color: var(--accent2);
  box-shadow: 0 0 20px var(--accent2);
  animation: ring-mid 6s linear infinite reverse;
}
.compass-ring-inner {
  inset: 40px;
  border-color: var(--accent3);
  box-shadow: 0 0 15px var(--accent3);
  animation: ring-inner 4s linear infinite;
}
@keyframes ring-outer { to { transform: rotateZ(360deg); } }
@keyframes ring-mid   { to { transform: rotateZ(360deg) rotateX(60deg); } }
@keyframes ring-inner { to { transform: rotateZ(-360deg) rotateY(45deg); } }
.compass-needle {
  position: absolute; top: 50%; left: 50%;
  transform: translate(-50%,-50%);
  font-size: 3.5rem; z-index: 10;
  animation: needle-spin 10s ease-in-out infinite;
  filter: drop-shadow(0 0 20px var(--accent));
}
@keyframes needle-spin {
  0%, 100% { transform: translate(-50%,-50%) rotate(0deg) scale(1); }
  25%  { transform: translate(-50%,-50%) rotate(15deg) scale(1.1); }
  50%  { transform: translate(-50%,-50%) rotate(-10deg) scale(0.95); }
  75%  { transform: translate(-50%,-50%) rotate(20deg) scale(1.05); }
}

/* ── 3D ROTATING GEAR (sidebar) ── */
.gear-3d {
  display: inline-block;
  animation: gear-spin 8s linear infinite;
  filter: drop-shadow(0 0 10px var(--accent));
  font-size: 1.5rem;
}
@keyframes gear-spin { to { transform: rotate(360deg); } }

/* ── 3D FLOATING CARDS ── */
.cc-card {
  background: linear-gradient(135deg, rgba(10,22,40,0.95), rgba(6,15,36,0.95));
  border: 1px solid rgba(0,212,255,0.2);
  border-radius: 16px; padding: 1.4rem; margin-bottom: 1rem;
  position: relative; overflow: hidden;
  transform-style: preserve-3d;
  transition: all 0.4s cubic-bezier(0.23, 1, 0.32, 1);
  animation: card-enter 0.6s cubic-bezier(0.23, 1, 0.32, 1) both;
  box-shadow: 0 4px 24px rgba(0,0,0,0.5), 0 0 0 1px rgba(0,212,255,0.05);
}
.cc-card::before {
  content: '';
  position: absolute; top: 0; left: 0; right: 0; height: 1px;
  background: linear-gradient(90deg, transparent, var(--accent), var(--accent2), transparent);
  animation: card-shimmer 4s ease-in-out infinite;
}
.cc-card::after {
  content: '';
  position: absolute; inset: 0; z-index: -1; border-radius: 16px;
  background: radial-gradient(ellipse at var(--mx, 50%) var(--my, 50%), rgba(0,212,255,0.08), transparent 60%);
  opacity: 0; transition: opacity 0.3s;
}
.cc-card:hover {
  border-color: rgba(0,212,255,0.5);
  box-shadow: 0 8px 40px rgba(0,0,0,0.7), 0 0 30px rgba(0,212,255,0.15), 0 0 0 1px rgba(0,212,255,0.3);
  transform: translateY(-4px) rotateX(2deg);
}
.cc-card:hover::after { opacity: 1; }
@keyframes card-enter {
  from { opacity: 0; transform: translateY(30px) rotateX(10deg); }
  to   { opacity: 1; transform: translateY(0) rotateX(0); }
}
@keyframes card-shimmer {
  0%, 100% { opacity: 0.3; transform: scaleX(0.5); }
  50% { opacity: 1; transform: scaleX(1); }
}

/* ── HERO SECTION ── */
.cc-hero {
  text-align: center; padding: 3.5rem 2rem;
  background: linear-gradient(135deg, rgba(0,212,255,0.05), rgba(124,58,237,0.08));
  border-radius: 24px;
  border: 1px solid rgba(0,212,255,0.15);
  margin-bottom: 1.5rem; position: relative; overflow: hidden;
  animation: hero-appear 1s cubic-bezier(0.23,1,0.32,1) both;
}
.cc-hero::before {
  content: '';
  position: absolute; inset: -100px;
  background: conic-gradient(from 0deg, transparent 60%, rgba(0,212,255,0.03) 70%, transparent 80%);
  animation: hero-bg-spin 30s linear infinite;
}
@keyframes hero-bg-spin { to { transform: rotate(360deg); } }
@keyframes hero-appear {
  from { opacity: 0; transform: scale(0.95) translateY(-20px); }
  to   { opacity: 1; transform: scale(1) translateY(0); }
}
.hero-title {
  font-family: 'Orbitron', monospace !important;
  font-size: clamp(2rem, 5vw, 3.5rem) !important;
  font-weight: 900 !important;
  background: linear-gradient(135deg, #fff 0%, var(--accent) 40%, var(--accent2) 80%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: none;
  animation: title-glow 4s ease-in-out infinite;
  letter-spacing: 2px;
  position: relative; z-index: 1;
}
@keyframes title-glow {
  0%, 100% { filter: brightness(1) drop-shadow(0 0 10px rgba(0,212,255,0.3)); }
  50% { filter: brightness(1.3) drop-shadow(0 0 25px rgba(0,212,255,0.6)); }
}
.hero-sub {
  color: var(--muted); font-size: 1.05rem; margin-top: .6rem;
  position: relative; z-index: 1;
  font-family: 'Noto Sans Tamil', sans-serif;
}

/* ── 3D ORBIT LOADER ── */
.orbit-3d-scene {
  display: flex; justify-content: center; align-items: center;
  height: 120px; perspective: 600px;
}
.orbit-system {
  position: relative; width: 80px; height: 80px;
  transform-style: preserve-3d;
  animation: orbit-system-tilt 4s ease-in-out infinite alternate;
}
@keyframes orbit-system-tilt {
  from { transform: rotateX(20deg) rotateY(0deg); }
  to   { transform: rotateX(-20deg) rotateY(360deg); }
}
.orbit-planet {
  position: absolute; top: 50%; left: 50%;
  transform-origin: 40px 0;
  animation: planet-orbit linear infinite;
}
.orbit-planet::before {
  content: ''; width: 12px; height: 12px; border-radius: 50%;
  display: block; margin: -6px -6px;
  box-shadow: 0 0 15px currentColor;
}
.orbit-planet:nth-child(1) { color: var(--accent); animation-duration: 2s; transform-origin: 35px 0; }
.orbit-planet:nth-child(1)::before { background: var(--accent); }
.orbit-planet:nth-child(2) { color: var(--accent2); animation-duration: 3s; transform-origin: 28px 0; }
.orbit-planet:nth-child(2)::before { background: var(--accent2); }
.orbit-planet:nth-child(3) { color: var(--accent3); animation-duration: 1.5s; transform-origin: 20px 0; }
.orbit-planet:nth-child(3)::before { background: var(--accent3); }
@keyframes planet-orbit { to { transform: rotate(360deg); } }
.orbit-core { position: absolute; top: 50%; left: 50%;
  transform: translate(-50%,-50%);
  width: 20px; height: 20px; border-radius: 50%;
  background: radial-gradient(circle, #fff, var(--accent));
  box-shadow: 0 0 20px var(--accent), 0 0 40px var(--accent);
  animation: core-pulse 1.5s ease-in-out infinite alternate;
}
@keyframes core-pulse {
  from { transform: translate(-50%,-50%) scale(1); box-shadow: 0 0 20px var(--accent); }
  to   { transform: translate(-50%,-50%) scale(1.3); box-shadow: 0 0 40px var(--accent), 0 0 80px rgba(0,212,255,0.3); }
}

/* ── 3D SPINNING DNA / HELIX (for science careers) ── */
.helix-container {
  display: flex; justify-content: center; padding: 1rem;
}
.helix {
  display: flex; flex-direction: column; gap: 4px;
  animation: helix-spin 6s linear infinite;
}
@keyframes helix-spin { to { transform: rotateY(360deg); } }
.helix-rung {
  display: flex; align-items: center; gap: 8px;
  animation: helix-wave ease-in-out infinite;
}
.helix-rung:nth-child(odd)  { animation-duration: 2s; }
.helix-rung:nth-child(even) { animation-duration: 2s; animation-delay: -1s; }
@keyframes helix-wave {
  0%, 100% { transform: translateX(0); }
  50% { transform: translateX(20px); }
}
.helix-dot {
  width: 10px; height: 10px; border-radius: 50%;
  background: var(--accent); box-shadow: 0 0 8px var(--accent);
}
.helix-dot.right { background: var(--accent2); box-shadow: 0 0 8px var(--accent2); }
.helix-line { flex: 1; height: 2px; background: linear-gradient(90deg, var(--accent), var(--accent2)); opacity: 0.5; }

/* ── 3D MECHANICAL GEAR SYSTEM ── */
.gear-system {
  display: flex; align-items: center; justify-content: center;
  gap: -10px; padding: 1rem;
}
.gear-item {
  position: relative; display: flex; align-items: center; justify-content: center;
  font-size: 2.5rem; filter: drop-shadow(0 0 8px var(--accent));
}
.gear-item:nth-child(1) { animation: gear-cw 4s linear infinite; color: var(--accent); }
.gear-item:nth-child(2) { animation: gear-ccw 3s linear infinite; color: var(--accent2); font-size: 2rem; margin: 0 -8px; }
.gear-item:nth-child(3) { animation: gear-cw 5s linear infinite; color: var(--accent3); font-size: 1.5rem; }
@keyframes gear-cw  { to { transform: rotate(360deg); } }
@keyframes gear-ccw { to { transform: rotate(-360deg); } }

/* ── PROGRESS BAR 3D ── */
.cc-progress {
  height: 8px; border-radius: 4px; background: rgba(255,255,255,0.05);
  margin: .5rem 0; overflow: hidden;
  box-shadow: inset 0 2px 4px rgba(0,0,0,0.5);
}
.cc-progress-fill {
  height: 100%; border-radius: 4px;
  background: linear-gradient(90deg, var(--accent), var(--accent2));
  box-shadow: 0 0 10px var(--accent);
  animation: progress-grow .8s cubic-bezier(0.23,1,0.32,1) both;
  position: relative; overflow: hidden;
}
.cc-progress-fill::after {
  content: '';
  position: absolute; inset: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
  animation: progress-shine 2s ease-in-out infinite;
}
@keyframes progress-grow { from { width: 0 !important; } }
@keyframes progress-shine {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(300%); }
}

/* ── MATCH BADGE ── */
.match-badge {
  display: inline-flex; align-items: center; gap: 4px;
  padding: .3rem .8rem; border-radius: 20px;
  font-size: .78rem; font-weight: 700;
  background: linear-gradient(135deg, rgba(0,212,255,0.2), rgba(124,58,237,0.2));
  border: 1px solid rgba(0,212,255,0.4);
  color: var(--accent);
  animation: badge-pulse 3s ease-in-out infinite;
  font-family: 'Orbitron', monospace;
}
@keyframes badge-pulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(0,212,255,0.3); }
  50% { box-shadow: 0 0 0 6px rgba(0,212,255,0); }
}

/* ── CATEGORY BADGES ── */
.cat-badge {
  padding: .2rem .7rem; border-radius: 20px;
  font-size: .7rem; font-weight: 600;
  display: inline-block; letter-spacing: .5px;
}
.cat-tech     { background: rgba(0,212,255,0.15); color: #67e8f9; border: 1px solid rgba(0,212,255,0.3); }
.cat-medical  { background: rgba(0,255,136,0.15); color: #6ee7b7; border: 1px solid rgba(0,255,136,0.3); }
.cat-creative { background: rgba(245,158,11,0.15); color: #fde68a; border: 1px solid rgba(245,158,11,0.3); }
.cat-business { background: rgba(124,58,237,0.15); color: #c4b5fd; border: 1px solid rgba(124,58,237,0.3); }
.cat-science  { background: rgba(239,68,68,0.15); color: #fca5a5; border: 1px solid rgba(239,68,68,0.3); }
.cat-default  { background: rgba(107,138,176,0.15); color: var(--muted); border: 1px solid var(--border); }

/* ── STEP TIMELINE with 3D effect ── */
.step-item {
  display: flex; align-items: flex-start; gap: 1rem;
  margin-bottom: 1.2rem;
  animation: step-slide 0.5s cubic-bezier(0.23,1,0.32,1) both;
}
.step-item:nth-child(1) { animation-delay: .05s; }
.step-item:nth-child(2) { animation-delay: .1s; }
.step-item:nth-child(3) { animation-delay: .15s; }
.step-item:nth-child(4) { animation-delay: .2s; }
.step-item:nth-child(5) { animation-delay: .25s; }
@keyframes step-slide {
  from { opacity: 0; transform: translateX(-20px) rotateY(-10deg); }
  to   { opacity: 1; transform: translateX(0) rotateY(0); }
}
.step-num {
  width: 36px; height: 36px; min-width: 36px; border-radius: 50%;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  display: flex; align-items: center; justify-content: center;
  font-weight: 700; font-size: .85rem; color: white;
  font-family: 'Orbitron', monospace;
  box-shadow: 0 0 15px rgba(0,212,255,0.4);
  animation: step-num-pulse 3s ease-in-out infinite;
}
@keyframes step-num-pulse {
  0%, 100% { box-shadow: 0 0 15px rgba(0,212,255,0.4); }
  50% { box-shadow: 0 0 25px rgba(0,212,255,0.8), 0 0 50px rgba(0,212,255,0.2); }
}

/* ── ACHIEVEMENT BADGES ── */
.badge-wrap { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: .5rem; }
.badge {
  padding: .4rem 1rem; border-radius: 20px; font-size: .78rem; font-weight: 700;
  background: linear-gradient(135deg, rgba(245,158,11,0.2), rgba(239,68,68,0.15));
  color: var(--accent3); border: 1px solid rgba(245,158,11,0.3);
  animation: badge-appear .6s cubic-bezier(0.34,1.56,.64,1) both;
  font-family: 'Orbitron', monospace;
}
@keyframes badge-appear {
  from { transform: scale(0) rotate(-10deg); opacity: 0; }
  to   { transform: scale(1) rotate(0); opacity: 1; }
}

/* ── CHAT MESSAGES ── */
.chat-msg-user {
  background: linear-gradient(135deg, rgba(0,212,255,0.12), rgba(124,58,237,0.1));
  border-left: 3px solid var(--accent);
  padding: .9rem 1.1rem; border-radius: 0 14px 14px 14px;
  margin-bottom: .6rem; animation: msg-slide .3s ease;
  font-family: 'Noto Sans Tamil', 'Rajdhani', sans-serif;
}
.chat-msg-bot {
  background: rgba(10,22,40,0.8); border-left: 3px solid var(--accent2);
  padding: .9rem 1.1rem; border-radius: 0 14px 14px 14px;
  margin-bottom: 1rem; animation: msg-slide .3s ease;
  font-family: 'Noto Sans Tamil', 'Rajdhani', sans-serif;
}
@keyframes msg-slide {
  from { opacity: 0; transform: translateY(10px) scale(0.98); }
  to   { opacity: 1; transform: translateY(0) scale(1); }
}

/* ── METRIC CARDS 3D ── */
.metric-card {
  background: linear-gradient(135deg, rgba(10,22,40,0.9), rgba(6,15,36,0.9));
  border: 1px solid rgba(0,212,255,0.15); border-radius: 16px;
  padding: 1.3rem; text-align: center;
  transition: all .4s cubic-bezier(0.23,1,0.32,1);
  animation: metric-enter .7s cubic-bezier(0.23,1,0.32,1) both;
  position: relative; overflow: hidden;
}
.metric-card::before {
  content: '';
  position: absolute; top: -50%; left: -50%;
  width: 200%; height: 200%;
  background: conic-gradient(from 0deg, transparent, rgba(0,212,255,0.03), transparent);
  animation: metric-bg-rotate 10s linear infinite;
}
@keyframes metric-bg-rotate { to { transform: rotate(360deg); } }
@keyframes metric-enter {
  from { opacity: 0; transform: scale(0.8) rotateX(20deg); }
  to   { opacity: 1; transform: scale(1) rotateX(0); }
}
.metric-card:hover {
  border-color: rgba(0,212,255,0.4);
  transform: translateY(-5px) rotateX(5deg);
  box-shadow: 0 20px 60px rgba(0,0,0,0.5), 0 0 30px rgba(0,212,255,0.15);
}
.metric-val {
  font-family: 'Orbitron', monospace;
  font-size: 2rem; font-weight: 900;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  position: relative; z-index: 1;
}
.metric-label { color: var(--muted); font-size: .8rem; margin-top: .3rem; position: relative; z-index: 1; }

/* ── DETAIL BLOCK ── */
.detail-block {
  background: rgba(10,22,40,0.8);
  border: 1px solid rgba(0,212,255,0.15);
  border-left: 3px solid var(--accent);
  border-radius: 12px; padding: 1rem 1.2rem;
  margin-top: .5rem; animation: expand-in .4s ease;
  font-family: 'Noto Sans Tamil', 'Rajdhani', sans-serif;
  line-height: 1.8;
}
@keyframes expand-in {
  from { opacity: 0; transform: translateY(-10px) scaleY(0.8); }
  to   { opacity: 1; transform: translateY(0) scaleY(1); }
}

/* ── SIDEBAR ── */
section[data-testid="stSidebar"] {
  background: var(--bg2) !important;
  border-right: 1px solid rgba(0,212,255,0.1) !important;
}
section[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ── BUTTONS ── */
.stButton > button {
  background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(124,58,237,0.15)) !important;
  color: var(--accent) !important;
  border: 1px solid rgba(0,212,255,0.4) !important;
  border-radius: 10px !important;
  font-weight: 700 !important;
  padding: .55rem 1.5rem !important;
  font-size: .9rem !important;
  transition: all .3s ease !important;
  font-family: 'Rajdhani', 'Noto Sans Tamil', sans-serif !important;
  letter-spacing: .5px !important;
}
.stButton > button:hover {
  background: linear-gradient(135deg, rgba(0,212,255,0.3), rgba(124,58,237,0.3)) !important;
  border-color: var(--accent) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 25px rgba(0,212,255,0.25) !important;
}

/* ── INPUTS ── */
.stTextInput input, .stTextArea textarea {
  background: rgba(10,22,40,0.8) !important;
  color: var(--text) !important;
  border: 1px solid rgba(0,212,255,0.2) !important;
  border-radius: 10px !important;
  font-family: 'Noto Sans Tamil', 'Rajdhani', sans-serif !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
  border-color: var(--accent) !important;
  box-shadow: 0 0 0 3px rgba(0,212,255,0.1), 0 0 20px rgba(0,212,255,0.1) !important;
}

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--bg2); }
::-webkit-scrollbar-thumb { background: rgba(0,212,255,0.3); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }

/* ── FLOATING PARTICLES ── */
.particle-field {
  position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden;
}
.particle {
  position: absolute; border-radius: 50%;
  animation: particle-float linear infinite;
  opacity: 0;
}
@keyframes particle-float {
  0%   { transform: translateY(100vh) scale(0); opacity: 0; }
  10%  { opacity: 1; }
  90%  { opacity: 0.6; }
  100% { transform: translateY(-50px) scale(1.5); opacity: 0; }
}

/* ── MAIN CONTENT ── */
.main .block-container {
  padding: 1.5rem 2rem !important;
  max-width: 1200px !important;
}

/* ── 3D SCAN LINE EFFECT ── */
.scan-line {
  position: fixed; top: 0; left: 0; right: 0; height: 3px;
  background: linear-gradient(90deg, transparent, var(--accent), transparent);
  animation: scan 8s linear infinite;
  z-index: 9999; pointer-events: none; opacity: 0.4;
}
@keyframes scan {
  0%   { top: 0%; opacity: 0; }
  5%   { opacity: 0.4; }
  95%  { opacity: 0.4; }
  100% { top: 100%; opacity: 0; }
}

/* ── HOLOGRAPHIC SECTION HEADERS ── */
.section-header {
  font-family: 'Orbitron', monospace;
  font-size: 1.5rem; font-weight: 700;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  margin-bottom: 1rem; padding-bottom: .5rem;
  border-bottom: 1px solid rgba(0,212,255,0.2);
}

/* ── DEMAND INDICATORS ── */
.demand-very-high { color: #00ff88; }
.demand-high { color: var(--accent); }
.demand-medium { color: var(--accent3); }
.demand-low { color: var(--red); }

/* ── TAMIL FONT BOOST ── */
[lang="ta"], .tamil-text {
  font-family: 'Noto Sans Tamil', sans-serif !important;
  font-size: 1.05em;
  line-height: 1.9;
}

#MainMenu, footer, header { visibility: hidden !important; }
</style>

<!-- Scan line effect -->
<div class="scan-line"></div>

<!-- Floating particles -->
<div class="particle-field" id="particleField"></div>

<script>
// Generate floating particles
const field = document.getElementById('particleField');
if (field) {
  for (let i = 0; i < 25; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    const size = Math.random() * 4 + 2;
    const colors = ['rgba(0,212,255,0.6)', 'rgba(124,58,237,0.6)', 'rgba(245,158,11,0.4)'];
    p.style.cssText = `
      width: ${size}px; height: ${size}px;
      left: ${Math.random() * 100}%;
      background: ${colors[Math.floor(Math.random() * colors.length)]};
      box-shadow: 0 0 ${size * 3}px currentColor;
      animation-duration: ${Math.random() * 15 + 10}s;
      animation-delay: ${Math.random() * 15}s;
    `;
    field.appendChild(p);
  }
}
</script>
"""

def inject_css():
    st.markdown(get_3d_animations_css(), unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  SESSION STATE
# ══════════════════════════════════════════════════════════════════════════════
PAGES = ["home","register","quiz","results","roadmap","dashboard","chatbot","admin"]

def init_state():
    defaults = {
        "page": "home", "lang": "en",
        "user_data": {}, "quiz_idx": 0, "quiz_answers": [],
        "quiz_done": False, "recommended": [],
        "selected_career": None, "saved_careers": [],
        "chat_history": [],
        "session_id": hashlib.md5(str(random.random()).encode()).hexdigest()[:12],
        "admin_logged": False, "badges": [],
        "expanded_sections": {},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def goto(page):
    st.session_state.page = page
    st.rerun()

def award_badge(name):
    if name not in st.session_state.badges:
        st.session_state.badges.append(name)

# ══════════════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
def render_sidebar():
    lang = st.session_state.get("lang","en")
    page_labels = {
        "home": T("home"), "register": T("register"), "quiz": T("quiz"),
        "results": T("results"), "roadmap": T("roadmap"),
        "dashboard": T("dashboard"), "chatbot": T("chatbot"), "admin": T("admin")
    }
    page_icons = {
        "home":"🏠", "register":"📝", "quiz":"🎯", "results":"✨",
        "roadmap":"🗺️", "dashboard":"📊", "chatbot":"🤖", "admin":"🔐"
    }

    with st.sidebar:
        st.markdown(f"""
        <div style="text-align:center;padding:1rem 0;">
          <div style="font-family:'Orbitron',monospace;font-size:1.3rem;font-weight:900;
            background:linear-gradient(135deg,#00d4ff,#7c3aed);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
            🧭 {T("app_title").replace("🧭 ","")}
          </div>
          <div class="gear-3d" style="margin-top:.3rem;">⚙️</div>
          <div style="color:#6b8ab0;font-size:.72rem;margin-top:.2rem;font-family:'Noto Sans Tamil',sans-serif;">
            {T("ai_career_guide")}
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        lang_choice = st.selectbox(
            T("language"),
            options=["en","ta"],
            format_func=lambda x: "🇬🇧 English" if x == "en" else "🇮🇳 தமிழ்",
            index=0 if lang == "en" else 1,
            key="lang_select"
        )
        if lang_choice != lang:
            st.session_state.lang = lang_choice
            st.rerun()

        st.markdown("---")
        st.markdown(f"<div style='color:#6b8ab0;font-size:.8rem;font-weight:700;margin-bottom:.5rem;font-family:Orbitron,monospace;'>{T('navigation')}</div>", unsafe_allow_html=True)

        for page_key in PAGES:
            if page_key == "admin":
                continue
            label = f"{page_icons[page_key]} {page_labels[page_key]}"
            is_active = st.session_state.page == page_key
            if st.button(label, key=f"nav_{page_key}", use_container_width=True,
                         type="primary" if is_active else "secondary"):
                goto(page_key)

        st.markdown("---")
        if st.button(f"🔐 {T('admin')}", use_container_width=True):
            goto("admin")

        if st.session_state.recommended:
            st.markdown(f"""
            <div style="background:rgba(0,212,255,0.08);border:1px solid rgba(0,212,255,0.2);
                 border-radius:10px;padding:.7rem;margin-top:.5rem;text-align:center;">
              <div style="font-family:'Orbitron',monospace;font-size:1.2rem;color:#00d4ff;">
                {len(st.session_state.recommended)}
              </div>
              <div style="color:#6b8ab0;font-size:.72rem;font-family:'Noto Sans Tamil',sans-serif;">
                {T('career_paths')}
              </div>
            </div>
            """, unsafe_allow_html=True)

        if st.session_state.badges:
            st.markdown(f"<div style='margin-top:.5rem;color:#f59e0b;font-size:.8rem;text-align:center;'>🏅 {len(st.session_state.badges)} badges</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  NAV BUTTONS
# ══════════════════════════════════════════════════════════════════════════════
def nav_buttons(pos="top"):
    idx = PAGES.index(st.session_state.page)
    c1, _, c3 = st.columns([1, 8, 1])
    with c1:
        if idx > 0:
            if st.button(T("prev"), key=f"prev_{pos}"):
                goto(PAGES[idx-1])
    with c3:
        if idx < len(PAGES)-1 and st.session_state.page not in ["admin","chatbot"]:
            if st.button(T("next"), key=f"next_{pos}"):
                goto(PAGES[idx+1])

# ══════════════════════════════════════════════════════════════════════════════
#  HELPER: render expandable sections
# ══════════════════════════════════════════════════════════════════════════════
def render_section(title, data, depth=0, parent_key=""):
    key = f"expand_{parent_key}_{title}"
    is_open = st.session_state.expanded_sections.get(key, False)
    indent = depth * 22
    colors = ["#00d4ff","#7c3aed","#f59e0b","#00ff88"]
    color = colors[depth % 4]
    icon = "▼" if is_open else "▶"

    if st.button(f"{icon} {title}", key=f"btn_{key}", use_container_width=(depth==0)):
        st.session_state.expanded_sections[key] = not is_open
        st.rerun()

    if is_open:
        st.markdown(f"""
        <div class="detail-block" style="margin-left:{indent}px;">
          <p style="color:#a0b8d0;line-height:1.85;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">{data['text']}</p>
        </div>
        """, unsafe_allow_html=True)
        if "children" in data:
            for ct, cd in data["children"].items():
                render_section(ct, cd, depth+1, key)

def demand_color(d):
    return {"Very High":"#00ff88","High":"#00d4ff","Medium":"#f59e0b","Low":"#ff4444"}.get(d, "#6b8ab0")

CAT_COLOR = {
    "Technology":"cat-tech","Medical":"cat-medical","Creative":"cat-creative",
    "Business":"cat-business","Science":"cat-science",
}
def cat_class(cat):
    return CAT_COLOR.get(cat, "cat-default")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: HOME
# ══════════════════════════════════════════════════════════════════════════════
def page_home():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"""
    <div class="cc-hero">
      <div class="hero-title">{T("app_title")}</div>
      <div class="hero-sub">{T("welcome_sub")}</div>
      <div style="color:#4a6080;font-size:.82rem;margin-top:.4rem;font-family:'Noto Sans Tamil',sans-serif;">
        {"பள்ளி இடைவிலகல் → PhD | தமிழ் & English | இலவசம்" if lang=="ta" else "School Dropout → PhD | Tamil & English | Free | 1000+ Careers"}
      </div>
    </div>
    """, unsafe_allow_html=True)

    # 3D Animated Compass
    st.markdown("""
    <div class="compass-scene">
      <div class="compass-3d-wrap">
        <div class="compass-ring compass-ring-outer"></div>
        <div class="compass-ring compass-ring-mid"></div>
        <div class="compass-ring compass-ring-inner"></div>
        <div class="compass-needle">🧭</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Quick action buttons
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button(f"📝 {T('register')}", use_container_width=True): goto("register")
    with c2:
        if st.button(f"🎯 {T('quiz')}", use_container_width=True): goto("quiz")
    with c3:
        if st.button(f"🤖 {T('chatbot')}", use_container_width=True): goto("chatbot")
    with c4:
        if st.button(f"📊 {T('admin')}", use_container_width=True): goto("admin")

    st.markdown("---")

    # 3D Gear system decoration
    st.markdown("""
    <div class="gear-system">
      <div class="gear-item">⚙️</div>
      <div class="gear-item">⚙️</div>
      <div class="gear-item">⚙️</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"<div class='section-header'>{T('explore_platform')}</div>", unsafe_allow_html=True)
    st.markdown(f"<p style='color:#6b8ab0;font-size:.85rem;margin-bottom:1rem;font-family:\"Noto Sans Tamil\",sans-serif;'>{T('click_expand')}</p>", unsafe_allow_html=True)

    sections = HOME_SECTIONS.get(lang, HOME_SECTIONS["en"])
    for sk, sd in sections.items():
        render_section(T(sk), sd, depth=0, parent_key="home")

    # Stats
    st.markdown("---")
    st.markdown(f"<div class='section-header'>{T('platform_stats')}</div>", unsafe_allow_html=True)
    users = get_all_users()
    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ("🛸", f"{len(BASE_CAREERS)}+", T("career_paths")),
        ("👥", str(len(users)), T("users_registered")),
        ("🎓", T("all_levels"), T("education_coverage")),
        ("🌐", "EN + தமிழ்", T("languages")),
    ]
    for col, (icon, val, label) in zip([c1,c2,c3,c4], stats):
        with col:
            st.markdown(f"""
            <div class="metric-card">
              <div style="font-size:1.8rem;margin-bottom:.3rem;">{icon}</div>
              <div class="metric-val">{val}</div>
              <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: REGISTER
# ══════════════════════════════════════════════════════════════════════════════
def page_register():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>📝 {T('register')}</div>", unsafe_allow_html=True)
    st.markdown(f"<p style='color:#6b8ab0;font-family:\"Noto Sans Tamil\",sans-serif;'>{'AI பரிந்துரைகளைப் பெற உங்கள் விவரங்களை நிரப்பவும்' if lang=='ta' else 'Fill in your details to get personalized AI career recommendations'}</p>", unsafe_allow_html=True)

    with st.form("reg_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input(T("name"), placeholder=T("name"))
            age  = st.number_input(T("age"), min_value=8, max_value=80, value=18)
        with col2:
            edu_opts = EDU_OPTIONS.get(lang, EDU_OPTIONS["en"])
            edu  = st.selectbox(T("education"), edu_opts)

        interests_opts = INTEREST_OPTIONS.get(lang, INTEREST_OPTIONS["en"])
        interests = st.multiselect(T("interests"), interests_opts)
        skills_opts = SKILL_OPTIONS.get(lang, SKILL_OPTIONS["en"])
        skills    = st.multiselect(T("skills"), skills_opts)
        free_text = st.text_area(T("free_text"), placeholder=T("free_text_placeholder"), height=100)

        submitted = st.form_submit_button(T("submit"), use_container_width=True)

    if submitted:
        if not name.strip():
            st.error(T("enter_name"))
            return

        interests_str = ", ".join(interests)
        skills_str = ", ".join(skills)

        with st.spinner(T("analyzing")):
            recommended = match_careers(interests_str, skills_str, edu, free_text)

        st.session_state.user_data = {
            "name": name, "age": age, "education": edu,
            "interests": interests_str, "skills": skills_str, "free_text": free_text,
        }
        st.session_state.recommended = recommended
        save_user(name, age, edu, interests_str, skills_str, free_text,
                  st.session_state.quiz_answers, recommended[:10])
        award_badge("📝 Profile Complete" if lang=="en" else "📝 சுயவிவரம் முழுமை")
        award_badge("✨ First Career Found" if lang=="en" else "✨ முதல் தொழில்")

        st.success(T("profile_saved", n=len(recommended)))

        st.markdown("""
        <div class="orbit-3d-scene">
          <div class="orbit-system">
            <div class="orbit-core"></div>
            <div class="orbit-planet"></div>
            <div class="orbit-planet"></div>
            <div class="orbit-planet"></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        import time; time.sleep(1)
        goto("results")

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: QUIZ
# ══════════════════════════════════════════════════════════════════════════════
def page_quiz():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>🎯 {T('quiz_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<p style='color:#6b8ab0;font-family:\"Noto Sans Tamil\",sans-serif;'>{T('quiz_sub')}</p>", unsafe_allow_html=True)

    questions = QUIZ_QUESTIONS.get(lang, QUIZ_QUESTIONS["en"])

    if st.session_state.quiz_done:
        st.success(T("quiz_complete", n=len(st.session_state.quiz_answers)))
        st.markdown(f"<p style='color:#a0b8d0;font-family:\"Noto Sans Tamil\",sans-serif;'>{T('quiz_done_msg')}</p>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button(f"📝 {T('register_profile')}", use_container_width=True): goto("register")
        with c2:
            if st.button(f"🔄 {T('retake_quiz')}", use_container_width=True):
                st.session_state.quiz_idx = 0
                st.session_state.quiz_answers = []
                st.session_state.quiz_done = False
                st.rerun()
        nav_buttons("bottom")
        return

    idx = st.session_state.quiz_idx
    total = len(questions)
    q_data = questions[idx]
    progress = idx / total

    st.markdown(f"""
    <div style="color:#6b8ab0;font-size:.85rem;margin-bottom:.5rem;font-family:'Noto Sans Tamil','Orbitron',monospace;">
      {T("question_of", i=idx+1, total=total)}
    </div>
    <div class="cc-progress">
      <div class="cc-progress-fill" style="width:{progress*100:.0f}%;"></div>
    </div>
    """, unsafe_allow_html=True)

    # 3D orbit loader showing progress
    st.markdown(f"""
    <div class="cc-card" style="margin-top:1rem;">
      <h3 style="color:#e0eeff;margin-bottom:1.2rem;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;font-size:1.15rem;">
        {q_data['q']}
      </h3>
    </div>
    """, unsafe_allow_html=True)

    option_icons = ["🅰️","🅱️","🆑","🅳️"]
    for i, option in enumerate(q_data["options"]):
        if st.button(f"  {option_icons[i]}  {option}", key=f"q{idx}_opt{i}", use_container_width=True):
            st.session_state.quiz_answers.append(q_data["map"][i])
            st.session_state.quiz_idx += 1
            if st.session_state.quiz_idx >= total:
                st.session_state.quiz_done = True
                award_badge("🎯 Quiz Master" if lang=="en" else "🎯 வினாடி வினா வீரர்")
                combined = " ".join(st.session_state.quiz_answers)
                if not st.session_state.user_data:
                    st.session_state.user_data = {"name":"Quiz User","age":18,"education":"diploma","interests":combined,"skills":combined,"free_text":combined}
                ud = st.session_state.user_data
                st.session_state.recommended = match_careers(
                    ud.get("interests","") + " " + combined,
                    ud.get("skills","") + " " + combined,
                    ud.get("education","diploma"), combined
                )
            st.rerun()

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: RESULTS
# ══════════════════════════════════════════════════════════════════════════════
def page_results():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>✨ {T('recommended')}</div>", unsafe_allow_html=True)

    recs = st.session_state.recommended
    if not recs:
        st.info(T("no_recs"))
        c1, c2 = st.columns(2)
        with c1:
            if st.button(f"📝 {T('register')}", use_container_width=True): goto("register")
        with c2:
            if st.button(f"🎯 {T('quiz')}", use_container_width=True): goto("quiz")
        return

    user_name = st.session_state.user_data.get("name","User")
    st.markdown(f"<p style='color:#6b8ab0;font-family:\"Noto Sans Tamil\",sans-serif;'>{T('showing_matches', n=len(recs), name=user_name)}</p>", unsafe_allow_html=True)

    c1, c2 = st.columns([2,1])
    with c1:
        cats = sorted(set(c["cat"] for _,c in recs))
        cat_filter = st.multiselect(T("filter_category"), cats, default=cats)
    with c2:
        sort_by = st.selectbox(T("sort_by"), [T("match_score"), T("demand")], index=0)

    filtered = [(s,c) for s,c in recs if c["cat"] in cat_filter]
    award_badge("🔭 Career Explorer" if lang=="en" else "🔭 தொழில் ஆராய்ச்சியாளர்")

    for i, (score, career) in enumerate(filtered):
        col_main, col_btn = st.columns([5, 1])
        with col_main:
            dc = demand_color(career["demand"])
            cc = cat_class(career["cat"])
            st.markdown(f"""
            <div class="cc-card">
              <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:.5rem;">
                <div>
                  <span style="font-size:1.05rem;font-weight:700;color:#e0eeff;font-family:'Rajdhani',sans-serif;">
                    {career['title']}
                  </span>
                  <span class="cat-badge {cc}" style="margin-left:.6rem;">{career['cat']}</span>
                </div>
                <span class="match-badge">{score}% {T('match')}</span>
              </div>
              <div style="display:flex;gap:1.5rem;margin-top:.6rem;flex-wrap:wrap;">
                <span style="color:#6b8ab0;font-size:.85rem;">💰 {career['salary']}</span>
                <span style="color:{dc};font-size:.85rem;">📈 {career['demand']}</span>
                <span style="color:#6b8ab0;font-size:.85rem;">🎓 {career['edu_min'].title()}</span>
              </div>
              <div class="cc-progress" style="margin-top:.6rem;">
                <div class="cc-progress-fill" style="width:{score}%;"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        with col_btn:
            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            if st.button(f"🗺️", key=f"rm_{i}_{career['title'][:8]}", use_container_width=True):
                st.session_state.selected_career = career
                goto("roadmap")
            if st.button(f"💾", key=f"sv_{i}_{career['title'][:8]}", use_container_width=True):
                if career["title"] not in st.session_state.saved_careers:
                    st.session_state.saved_careers.append(career["title"])
                    save_career(st.session_state.session_id, career["title"])
                    st.toast(f"✅ {T('saved')}: {career['title']}")

    st.markdown("---")
    st.markdown(f"<div class='section-header'>📥 {T('download_pdf')}</div>", unsafe_allow_html=True)
    if st.button(f"📥 {T('generate_pdf')}", use_container_width=True):
        with st.spinner("⚙️ Generating..."):
            pdf_bytes, mime_type, ext = generate_pdf(user_name, filtered[:10])
        lbl = f"📄 {T('download_pdf_btn')}" if ext=="pdf" else f"📝 {T('download_txt_btn')}"
        st.download_button(lbl, data=pdf_bytes,
            file_name=f"career_roadmap_{user_name.replace(' ','_')}.{ext}",
            mime=mime_type, use_container_width=True)
        if ext != "pdf":
            st.info(T("install_fpdf"))

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: ROADMAP
# ══════════════════════════════════════════════════════════════════════════════
def page_roadmap():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    career = st.session_state.selected_career
    if not career:
        st.info(T("no_career_selected"))
        if st.button(T("go_results")): goto("results")
        return

    cat = career.get("cat","Technology")
    bg_colors = {"Technology":"rgba(0,212,255,0.05)","Medical":"rgba(0,255,136,0.05)",
                 "Creative":"rgba(245,158,11,0.05)"}
    bg = bg_colors.get(cat, "rgba(124,58,237,0.05)")

    st.markdown(f"""
    <div class="cc-card" style="background:{bg};border-color:rgba(0,212,255,0.3);">
      <div style="font-family:'Orbitron',monospace;font-size:1.8rem;font-weight:900;color:#fff;">
        {career['title']}
      </div>
      <div style="color:#6b8ab0;margin-top:.4rem;font-size:.88rem;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
        {cat} &nbsp;|&nbsp;
        <span style="color:{demand_color(career['demand'])};">{T('demand')}: {career['demand']}</span>
        &nbsp;|&nbsp; 💰 {career['salary']}
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3,2])

    with col1:
        st.markdown(f"<div class='section-header' style='font-size:1.1rem;'>🗺️ {T('steps')}</div>", unsafe_allow_html=True)
        for j, step in enumerate(career["steps"], 1):
            st.markdown(f"""
            <div class="step-item">
              <div class="step-num">{j}</div>
              <div style="padding-top:.4rem;color:#a0b8d0;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">{step}</div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"<div class='section-header' style='font-size:1.1rem;'>🎯 {T('skills_needed')}</div>", unsafe_allow_html=True)
        for skill in career["skills_needed"]:
            st.markdown(f"""
            <div style="background:rgba(0,212,255,0.08);border:1px solid rgba(0,212,255,0.2);
                 border-radius:8px;padding:.5rem 1rem;margin-bottom:.4rem;
                 color:#67e8f9;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
              ✓ {skill}
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"<div class='section-header' style='font-size:1rem;margin-top:1rem;'>📋 {T('roadmap_details')}</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="cc-card" style="padding:1rem;">
          <div style="display:flex;flex-direction:column;gap:.5rem;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
            <div><span style="color:#6b8ab0;">💰 {T('salary_range')}:</span> <strong style="color:#e0eeff;">{career['salary']}</strong></div>
            <div><span style="color:#6b8ab0;">📈 {T('job_demand')}:</span> <strong style="color:{demand_color(career['demand'])};">{career['demand']}</strong></div>
            <div><span style="color:#6b8ab0;">🎓 {T('education_needed')}:</span> <strong style="color:#e0eeff;">{career['edu_min'].title()}</strong></div>
            <div><span style="color:#6b8ab0;">📂 {T('category')}:</span> <strong style="color:#e0eeff;">{cat}</strong></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # 3D DNA Helix animation (decorative, represents career growth)
    st.markdown("""
    <div class="helix-container">
      <div class="helix">
        """ + "".join([f"""<div class="helix-rung"><div class="helix-dot"></div><div class="helix-line"></div><div class="helix-dot right"></div></div>""" for _ in range(8)]) + """
      </div>
    </div>
    """, unsafe_allow_html=True)

    if HAS_PLOTLY and career["skills_needed"]:
        st.markdown(f"<div class='section-header' style='font-size:1rem;'>📊 {T('skills_radar')}</div>", unsafe_allow_html=True)
        skills = career["skills_needed"][:6]
        vals = [random.randint(70,100) for _ in skills]
        fig = go.Figure(data=go.Scatterpolar(
            r=vals, theta=skills, fill='toself',
            line=dict(color='#00d4ff', width=2),
            fillcolor='rgba(0,212,255,0.15)',
            marker=dict(size=6, color='#00d4ff')
        ))
        fig.update_layout(
            polar=dict(
                bgcolor='rgba(6,15,36,0)',
                radialaxis=dict(visible=True, range=[0,100], color='#4a6080', gridcolor='rgba(0,212,255,0.1)'),
                angularaxis=dict(color='#6b8ab0', gridcolor='rgba(0,212,255,0.05)')
            ),
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            height=280, margin=dict(t=20,b=20,l=20,r=20),
            font=dict(color='#a0b8d0', family='Rajdhani')
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    if st.button(f"📥 {T('download_this_roadmap')}", use_container_width=True):
        user_name = st.session_state.user_data.get("name","User")
        pdf_bytes, mime_type, ext = generate_pdf(user_name, [(100, career)])
        lbl = f"📄 {T('download_pdf_btn')}" if ext=="pdf" else f"📝 {T('download_txt_btn')}"
        st.download_button(lbl, data=pdf_bytes,
            file_name=f"roadmap_{career['title'].replace(' ','_')}.{ext}",
            mime=mime_type, use_container_width=True)

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
def page_dashboard():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>📊 {T('dashboard_title')}</div>", unsafe_allow_html=True)

    user = st.session_state.user_data
    if not user:
        st.info(T("complete_profile"))
        if st.button(f"📝 {T('register_now')}", use_container_width=True): goto("register")
        return

    col1, col2 = st.columns([2,1])
    with col1:
        st.markdown(f"""
        <div class="cc-card">
          <div style="font-family:'Orbitron',monospace;font-size:1.2rem;color:#00d4ff;">👤 {user.get('name','User')}</div>
          <div style="color:#6b8ab0;margin-top:.5rem;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
            🎂 {T('age_label')}: {user.get('age','-')} &nbsp;|&nbsp; 🎓 {user.get('education','-')[:40]}
          </div>
          <div style="margin-top:.5rem;color:#a0b8d0;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
            💡 {T('interests_label')}: {(user.get('interests','-') or '-')[:80]}
          </div>
          <div style="margin-top:.3rem;color:#a0b8d0;font-family:'Noto Sans Tamil','Rajdhani',sans-serif;">
            🛠️ {T('skills_label')}: {(user.get('skills','-') or '-')[:80]}
          </div>
        </div>
        """, unsafe_allow_html=True)

        fields = ["name","age","education","interests","skills","free_text"]
        filled = sum(1 for f in fields if user.get(f))
        pct = int(filled / len(fields) * 100)
        st.markdown(f"""
        <div style="color:#6b8ab0;font-size:.82rem;margin-top:.5rem;font-family:'Noto Sans Tamil',sans-serif;">
          {T('profile_completion')}: {pct}%
        </div>
        <div class="cc-progress">
          <div class="cc-progress-fill" style="width:{pct}%;"></div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"<div class='section-header' style='font-size:1rem;'>🏅 {T('badges')}</div>", unsafe_allow_html=True)
        if st.session_state.badges:
            badges_html = "".join(f'<span class="badge">{b}</span>' for b in st.session_state.badges)
            st.markdown(f'<div class="badge-wrap">{badges_html}</div>', unsafe_allow_html=True)
        else:
            st.info(T("earn_badges"))

    st.markdown("---")
    st.markdown(f"<div class='section-header' style='font-size:1rem;'>💾 {T('saved_careers')}</div>", unsafe_allow_html=True)
    saved = st.session_state.saved_careers
    if saved:
        for title in saved:
            career_obj = next((c for c in BASE_CAREERS if c["title"]==title), None)
            if career_obj:
                c1, c2 = st.columns([4,1])
                with c1:
                    st.markdown(f"""
                    <div class="cc-card" style="padding:1rem;">
                      <strong style="color:#e0eeff;font-family:'Rajdhani',sans-serif;">{career_obj['title']}</strong>
                      <span style="color:#6b8ab0;font-size:.82rem;margin-left:.8rem;">
                        {career_obj['cat']} | {career_obj['salary']}
                      </span>
                    </div>
                    """, unsafe_allow_html=True)
                with c2:
                    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
                    if st.button("🗺️", key=f"d_rm_{title[:8]}", use_container_width=True):
                        st.session_state.selected_career = career_obj
                        goto("roadmap")
    else:
        st.info(T("no_saved"))

    if HAS_PLOTLY and st.session_state.recommended:
        st.markdown("---")
        st.markdown(f"<div class='section-header' style='font-size:1rem;'>📈 {T('top_matches')}</div>", unsafe_allow_html=True)
        top10 = st.session_state.recommended[:10]
        labels = [c["title"][:22] for _,c in top10]
        scores = [s for s,_ in top10]
        fig = go.Figure(go.Bar(
            x=scores, y=labels, orientation='h',
            marker=dict(
                color=scores, colorscale=[[0,'rgba(124,58,237,0.7)'],[1,'rgba(0,212,255,0.9)']],
                line=dict(width=0)
            ),
            text=[f"{s}%" for s in scores], textposition='outside',
        ))
        fig.update_layout(
            xaxis=dict(range=[0,115], color='#4a6080', title='Match %', gridcolor='rgba(0,212,255,0.05)'),
            yaxis=dict(color='#6b8ab0'),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(6,15,36,0.3)',
            height=400, margin=dict(t=10,b=20,l=10,r=60),
            font=dict(color='#a0b8d0', family='Rajdhani'),
        )
        st.plotly_chart(fig, use_container_width=True)

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: CHATBOT
# ══════════════════════════════════════════════════════════════════════════════
def page_chatbot():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>🤖 {T('chatbot_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<p style='color:#6b8ab0;font-family:\"Noto Sans Tamil\",sans-serif;'>{T('chatbot_sub')}</p>", unsafe_allow_html=True)

    suggestions_en = [
        "What careers suit a school dropout?",
        "How to become a Data Scientist?",
        "Top paying jobs in India?",
        "How to prepare for UPSC?",
        "Best creative careers?",
        "Careers in agriculture?",
        "Work from home careers?",
        "How to become a pilot?",
    ]
    suggestions_ta = [
        "பள்ளி இடைவிலகியவர்களுக்கு என்ன தொழில்?",
        "Data Scientist ஆவது எப்படி?",
        "இந்தியாவில் அதிக சம்பளம் கிடைக்கும் வேலைகள்?",
        "UPSC எப்படி தயாரிக்கவும்?",
        "சிறந்த படைப்பு தொழில்கள்?",
        "விவசாய தொழில்கள்?",
        "வீட்டிலிருந்து வேலை செய்யலாமா?",
        "Pilot ஆவது எப்படி?",
    ]
    suggestions = suggestions_ta if lang=="ta" else suggestions_en

    st.markdown(f"<p style='color:#6b8ab0;font-size:.82rem;font-family:\"Noto Sans Tamil\",sans-serif;'><strong style='color:#00d4ff;'>{T('quick_questions')}:</strong></p>", unsafe_allow_html=True)
    cols = st.columns(4)
    for i, sug in enumerate(suggestions):
        with cols[i % 4]:
            if st.button(sug[:35], key=f"sug_{i}", use_container_width=True):
                reply = chatbot_reply(sug)
                st.session_state.chat_history.append(("user", sug))
                st.session_state.chat_history.append(("bot", reply))
                log_chat(st.session_state.session_id, sug, reply)
                st.rerun()

    st.markdown("---")
    for sender, msg in st.session_state.chat_history:
        if sender == "user":
            st.markdown(f'<div class="chat-msg-user">👤 <strong>{T("you")}:</strong> {msg}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-msg-bot">🤖 <strong>{T("career_ai")}:</strong> {msg}</div>', unsafe_allow_html=True)

    c1, c2 = st.columns([5,1])
    with c1:
        user_msg = st.text_input(T("type_message"), key="chat_input", label_visibility="collapsed", placeholder=T("type_message"))
    with c2:
        send = st.button(T("send"), use_container_width=True)

    if send and user_msg.strip():
        reply = chatbot_reply(user_msg)
        st.session_state.chat_history.append(("user", user_msg))
        st.session_state.chat_history.append(("bot", reply))
        log_chat(st.session_state.session_id, user_msg, reply)
        st.rerun()

    if st.session_state.chat_history:
        if st.button(f"🗑️ {T('clear_chat')}", use_container_width=False):
            st.session_state.chat_history = []
            st.rerun()

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: ADMIN
# ══════════════════════════════════════════════════════════════════════════════
def page_admin():
    inject_css()
    nav_buttons("top")
    lang = st.session_state.get("lang","en")

    st.markdown(f"<div class='section-header'>🔐 {T('admin_title')}</div>", unsafe_allow_html=True)

    if not st.session_state.admin_logged:
        with st.form("admin_login"):
            uname = st.text_input(T("admin_username"))
            passw = st.text_input(T("admin_password"), type="password")
            login = st.form_submit_button(T("login"), use_container_width=True)
        if login:
            if uname == "admin" and passw == "admin123":
                st.session_state.admin_logged = True
                st.rerun()
            else:
                st.error(T("invalid_login"))
        return

    users = get_all_users()
    c1, c2, c3, c4 = st.columns(4)
    mets = [
        ("👥", str(len(users)), T("total_users")),
        ("📊", str(len(BASE_CAREERS)), T("careers_db")),
        ("💬", T("active"), T("chatbot_status")),
        ("🌐", T("local_cloud"), T("deployment")),
    ]
    for col, (icon, val, label) in zip([c1,c2,c3,c4], mets):
        with col:
            st.markdown(f"""
            <div class="metric-card">
              <div style="font-size:1.5rem;margin-bottom:.3rem;">{icon}</div>
              <div class="metric-val">{val}</div>
              <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    if users:
        if HAS_PLOTLY:
            st.markdown(f"<div class='section-header' style='font-size:1.1rem;'>📊 {T('user_analytics')}</div>", unsafe_allow_html=True)
            df = pd.DataFrame(users)
            c1, c2 = st.columns(2)
            with c1:
                if "education" in df.columns:
                    edu_counts = df["education"].str[:30].value_counts().head(8)
                    fig = px.bar(x=edu_counts.values, y=edu_counts.index, orientation='h',
                                 title=T("users_by_edu"),
                                 color=edu_counts.values, color_continuous_scale=['rgba(0,212,255,0.5)','rgba(0,212,255,1)'])
                    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(6,15,36,0.3)',
                                      font=dict(color='#a0b8d0',family='Rajdhani'), height=300, margin=dict(t=40,b=20))
                    st.plotly_chart(fig, use_container_width=True)
            with c2:
                if "age" in df.columns:
                    age_bins = pd.cut(df["age"].dropna(), bins=[0,14,18,25,35,50,100],
                                      labels=["<14","14-18","19-25","26-35","36-50","50+"])
                    age_counts = age_bins.value_counts().sort_index()
                    fig2 = px.pie(values=age_counts.values, names=age_counts.index.astype(str),
                                  title=T("users_by_age"),
                                  color_discrete_sequence=['#00d4ff','#7c3aed','#f59e0b','#00ff88','#ff4444','#a855f7'])
                    fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#a0b8d0',family='Rajdhani'), height=300)
                    st.plotly_chart(fig2, use_container_width=True)

        st.markdown(f"<div class='section-header' style='font-size:1rem;'>📋 {T('all_users')}</div>", unsafe_allow_html=True)
        df_show = pd.DataFrame(users)[["id","name","age","education","interests","created_at"]]
        st.dataframe(df_show, use_container_width=True, height=400)
        csv = df_show.to_csv(index=False)
        st.download_button(f"📥 {T('export_csv')}", data=csv, file_name="career_compass_users.csv", mime="text/csv")
    else:
        st.info(T("no_users"))

    if st.button(f"🔓 {T('logout')}"): 
        st.session_state.admin_logged = False
        goto("home")

    nav_buttons("bottom")

# ══════════════════════════════════════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════════════════════════════════════
render_sidebar()

PAGE_MAP = {
    "home":      page_home,
    "register":  page_register,
    "quiz":      page_quiz,
    "results":   page_results,
    "roadmap":   page_roadmap,
    "dashboard": page_dashboard,
    "chatbot":   page_chatbot,
    "admin":     page_admin,
}

PAGE_MAP.get(st.session_state.page, page_home)()