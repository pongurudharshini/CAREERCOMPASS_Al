# 🧭 AI Career Counseling Platform

A fully-featured, single-file Python web application for career guidance.  
**1000+ careers • AI matching • Tamil support • PDF reports • Zero API keys**

---

## ⚡ Quick Start (3 Steps)

### Step 1 — Install dependencies
```bash
pip install streamlit pandas scikit-learn plotly reportlab Pillow
```

### Step 2 — Run the app
```bash
streamlit run career_platform.py
```

### Step 3 — Open in browser
```
http://localhost:8501
```

---

## 🏗️ Project Structure
```
career_platform.py   ← The entire application (single file)
requirements.txt     ← Python dependencies
README.md            ← This file
careers.db           ← SQLite database (auto-created on first run)
```

---

## ✨ Features

| Feature | Details |
|---------|---------|
| 🤖 AI Matching | Rule-based logic + TF-IDF NLP cosine similarity |
| 🗂️ Career Database | 1000+ careers across 14 categories |
| 🎓 Education Range | School dropout (level 0) → PhD (level 7) |
| 🗺️ Roadmaps | Step-by-step roadmap for every career |
| 📥 PDF Download | Full career report via ReportLab |
| 🌐 Tamil Support | Full UI translation to Tamil |
| 🎯 Skills Quiz | 8-question personality assessment |
| 📊 Dashboard | Badges, progress tracking, saved careers |
| 🤖 Chatbot | Rule-based career Q&A bot |
| 🔐 Admin Panel | Analytics, user data, CSV export |
| 🎮 Gamification | Achievement badges |
| ⚡ 3D Animations | CSS animations, glassmorphism, particle effects |

---

## 🎓 Education Levels Covered

| Level | Education |
|-------|-----------|
| 0 | No formal education / School dropout |
| 1 | Primary School (1–5) |
| 2 | Middle School (6–8) |
| 3 | High School / Higher Secondary |
| 4 | Diploma / ITI / Vocational |
| 5 | Bachelor's Degree |
| 6 | Master's Degree |
| 7 | PhD / Doctorate |

---

## 📁 Career Categories

- 💻 Technology (30+ careers)
- 🏥 Medical & Health (20+ careers)
- 🎨 Creative & Arts (20+ careers)
- 💼 Business (20+ careers)
- 🎓 Education (15+ careers)
- ⚙️ Engineering (15+ careers)
- 🏛️ Government & Law (13+ careers)
- 🔬 Science (15+ careers)
- 🔧 Skilled Trades (20+ careers)
- 🏅 Sports & Fitness (10+ careers)
- 🏨 Hospitality (10+ careers)
- 🌾 Agriculture (10+ careers)
- 📺 Media (10+ careers)
- 💰 Finance (10+ careers)
- + Many more specialised careers

---

## 🔐 Admin Access

- Navigate to "Admin Panel" in the sidebar
- Default password: `admin123`
- Change this in production by modifying the `hashlib.md5(b"admin123")` line

---

## ☁️ Deployment

### Streamlit Cloud (Recommended — Free)
1. Push code to GitHub
2. Go to https://share.streamlit.io
3. Connect your repo → Deploy!

### Render
- Build: `pip install -r requirements.txt`
- Start: `streamlit run career_platform.py --server.port $PORT`

### Railway
- Add `Procfile`:
  ```
  web: streamlit run career_platform.py --server.port $PORT --server.address 0.0.0.0
  ```

### PythonAnywhere
- Upload file → Install requirements → Run in console

---

## 🛠️ Dependencies

```
streamlit        - Web framework
pandas           - Data handling
scikit-learn     - TF-IDF NLP matching (optional but recommended)
plotly           - Charts and visualisations (optional but recommended)
reportlab        - PDF generation (optional but recommended)
Pillow           - Image support
```

> The app gracefully handles missing optional dependencies.

---

## 🐛 Troubleshooting

**App won't start:**
```bash
pip install --upgrade streamlit
streamlit run career_platform.py
```

**PDF not downloading:**
```bash
pip install reportlab
```

**Charts not showing:**
```bash
pip install plotly
```

**NLP matching not working:**
```bash
pip install scikit-learn
```

---

## 📝 Notes

- The SQLite database (`careers.db`) is auto-created in the same directory
- All data is stored locally — no cloud services required
- The app works without internet after first load (fonts load from Google)
- Admin password should be changed before deploying publicly

---

*Built with ❤️ using Python & Streamlit | No API Keys | Runs 100% Locally*