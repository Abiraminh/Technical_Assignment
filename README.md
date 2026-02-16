📄 Mini Resume Management System

FastAPI + Streamlit | Technical Assignment

📌 Objective

Build a REST API using FastAPI with a Streamlit frontend that allows users to upload resumes, store candidate details, categorize candidates by skills and experience, and search/manage candidate profiles.

🛠 Tech Stack

Backend: FastAPI, SQLAlchemy, SQLite

Frontend: Streamlit

Language: Python

Database: SQLite

API Communication: REST (JSON + Multipart Form Data)

✨ Features
Backend (FastAPI)

Upload resumes (PDF / DOC / DOCX)

Store candidate metadata

Filter candidates by:

Skill

Years of Experience

Graduation Year

Fetch candidate by ID

Delete candidate

File storage for resumes

Frontend (Streamlit)

User-friendly resume upload form

Date picker for DOB

Dropdowns for education, experience type, and skills

Fresher support (auto sets experience to 0)

Search and view candidates

Validation to prevent empty submissions

📁 Project Structure
resume-management-api/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── uploads/
│
├── frontend/
│   └── app.py
│
├── requirements.txt
└── README.md

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/Abiraminh/Technical_Assignment.git
cd Technical_Assignment

2️⃣ Create Virtual Environment (Optional but Recommended)
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Backend (FastAPI)
cd backend
uvicorn main:app --reload


Backend will run at:

http://127.0.0.1:8000


Swagger Docs:

http://127.0.0.1:8000/docs

5️⃣ Run Frontend (Streamlit)

Open a new terminal:

cd frontend
streamlit run app.py


Frontend will run at:

http://localhost:8501

🔌 API Endpoints
Method	Endpoint	Description
POST	/upload	Upload resume + candidate details
GET	/candidates	List & filter candidates
GET	/candidates/{id}	Get candidate by ID
DELETE	/candidates/{id}	Delete candidate