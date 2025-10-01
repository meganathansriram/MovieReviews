# 🎬 MovieCritique – Django Movie Review App

MovieCritique is a Django-powered web application for browsing movies and reading user reviews. It features dynamic templates, admin-managed content, and a clean UI for showcasing films and feedback.

---

## 🚀 Features

✅ List of movies with genre, director, release date, and poster  
✅ Individual movie detail pages with reviews  
✅ Admin panel for managing movies and reviews  
✅ Responsive design using Milligram CSS  
✅ Star ratings and reviewer comments  
✅ Dynamic templates with template inheritance  
✅ SQLite database for local development

---

## 🖼️ Sample Movie Entry

### **Good Bad Ugly**
- **Genre:** Action, Gangster, Crime, Drama, Thriller  
- **Director:** Adhik Ravichandran  
- **Release Date:** April 10, 2025  
- **Synopsis:**  
  A former gangster is forced back into his violent ways after his son is falsely imprisoned. Starring Ajith Kumar in a triple role, with Trisha Krishnan and Arjun Das. High-octane action meets emotional depth and stylish visuals.

#### 📝 Review
- **Reviewer:** Meganandhan  
- **Rating:** ⭐ 5/10  
- **Comment:**  
  "Good Bad Ugly refers to its theatrical release date of April 10, 2025 in India, with a runtime of 2 hours and 19 minutes. The Tamil action film, starring Ajith Kumar and directed by Adhik Ravichandran, secured a UA certificate from the CBFC for its release."

---

## 📁 Project Structure

MovieCritique/ ├── reviews/ │ ├── models.py │ ├── views.py │ ├── urls.py │ ├── templates/ │ │ └── reviews/ │ │ ├── base.html │ │ ├── home.html │ │ └── movie_detail.html │ ├── admin.py │ └── migrations/ ├── static/ │ └── css/ ├── db.sqlite3 ├── manage.py └── README.md

Code

---

## ⚙️ Installation & Setup

1️⃣ **Clone the repository**
```bash
git clone https://github.com/meganathansriram/MovieReviews.git
cd MovieReviews
2️⃣ Create and activate virtual environment

bash
python -m venv env
env\Scripts\activate  # Windows
3️⃣ Install dependencies

bash
pip install -r requirements.txt
4️⃣ Run migrations

bash
python manage.py makemigrations
python manage.py migrate
5️⃣ Start the server

bash
python manage.py runserver
📊 Technologies Used
Backend: Django 5.2, SQLite

Frontend: HTML5, CSS3, Milligram

Tools: Git, GitHub, VS Code

Templates: Django Template Inheritance

📌 Highlights
Dynamic movie pages with reviews

Admin panel for managing content

Clean UI with responsive layout

Easy-to-extend models for future features

Ready for deployment to PythonAnywhere or Render

📧 Contact Me
Email: sriram21214g@gmail.com

Phone: +91-9360178382

LinkedIn: meganathan-r

GitHub: meganathansriram

✨ License
This project is licensed under the MIT License.
