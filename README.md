# 📘 Digital Notebook

A beautiful, Django-powered web application that serves as your personal notebook for stories, poems, and diary entries. It mimics a realistic paper aesthetic with a minimalistic design.

---

## ✨ Features
* **Full CRUD Functionality**: Easily Create, Read, Update, and Delete your personal notes.
* **Smart Search**: Find specific entries instantly by searching through titles, text content, or categories.
* **Premium UI**: Designed perfectly with pure CSS. The interface mimics a lined paper notebook with cursive heading fonts and a red margin line structure.
* **Multilingual Support (Nepali & Devanagari)**: Built-in support to seamlessly type and view stories/poems in both English and Nepali. It gracefully uses the curated *Noto Serif Devanagari* Google font for beautiful Devanagari letters.
* **Custom Categories**: Tag your writings (e.g., "Poem", "Diary", "Story") and filter visually.

---

## 🛠️ Built With (Tech Stack)
* **Backend Development**: [Django](https://www.djangoproject.com/) (Python Framework)
* **Database**: SQLite3 (Standard lightweight database shipped with Django)
* **Frontend Structure**: HTML5 (Django Templates)
* **Styling**: Vanilla CSS (Using Flexbox, CSS Grid, Gradients, and custom variables)
* **Typography / Fonts**: 
  * `Caveat` (for cursive notebook Titles)
  * `Lora` (for classic and highly readable English content)
  * `Noto Serif Devanagari` (for professional Nepali text presentation)
* **Icons**: FontAwesome 6

---

## 🚀 How It Was Made & Architecture
The project follows Django's standard **MVT (Model-View-Template)** architecture:
1. **Model (`notes/models.py`)**: A single data model `Note` holds all fields like `title`, `content`, `category`, and automatic creation/update timestamps. Wait, it also connects perfectly to the SQLite database without requiring SQL knowledge!
2. **Views (`notes/views.py`)**: Function-based views handle all of the core logic. Features like submitting an entry filter data using complex database queries (`Q` objects for searching).
3. **Templates (`notes/templates/`)**: 
   - Uses template inheritance (`base.html` -> child templates).
   - Global stylings were written under the `<style>` block in `base.html` for maintainability while smaller modules were isolated per page.
4. **Forms (`notes/forms.py`)**: Built utilizing Django's `ModelForm` so we could dynamically generate highly secure text fields and styled HTML widgets that map directly to our Note model.

---

## 🏃 Getting Started

### Prerequisites
Make sure you have [Python](https://www.python.org/) installed globally on your machine. 
*(Note: A Virtual Environment is recommended, but not strictly required if you already have Django installed globally).*

### Running the App Locally

1. Open your terminal in this directory.
2. **(If required) Install Django:** 
   ```bash
   pip install django
   ```
3. **Perform Migrations:** Generate and apply the database tables (only required on the first install):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```
5. **Open it in your Browser:** Navigate to `http://127.0.0.1:8000/`. Happy Writing!
