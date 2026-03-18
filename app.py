from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List
import sqlite3

app = FastAPI()

# Static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Database setup
DATABASE = 'database.db'

# Data Models
class User(BaseModel):
    id: int
    name: str
    age: int
    symptoms: List[str]

class Diagnosis(BaseModel):
    assessment: str
    severity: str

class Symptom(BaseModel):
    id: int
    name: str
    description: str

# Initialize database and seed data
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        age INTEGER NOT NULL,
                        symptoms TEXT
                    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS symptoms (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        description TEXT
                    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS assessments (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        user_id INTEGER,
                        assessment TEXT,
                        severity TEXT,
                        FOREIGN KEY(user_id) REFERENCES users(id)
                    )''')
    # Seed data
    cursor.execute("INSERT INTO symptoms (name, description) VALUES ('Fever', 'Elevated body temperature')")
    cursor.execute("INSERT INTO symptoms (name, description) VALUES ('Cough', 'Persistent cough')")
    conn.commit()
    conn.close()

init_db()

# Routes
@app.get('/', response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse('index.html', {"request": request})

@app.get('/chat', response_class=HTMLResponse)
async def chat(request: Request):
    return templates.TemplateResponse('chat.html', {"request": request})

@app.get('/about', response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse('about.html', {"request": request})

@app.get('/profile', response_class=HTMLResponse)
async def profile(request: Request):
    return templates.TemplateResponse('profile.html', {"request": request})

@app.get('/contact', response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse('contact.html', {"request": request})

# API Endpoints
@app.post('/api/diagnose')
async def diagnose(symptoms: List[str]):
    # Mock diagnosis logic
    if 'Fever' in symptoms:
        return JSONResponse(content={"assessment": "Common Cold", "severity": "Mild"})
    return JSONResponse(content={"assessment": "Unknown", "severity": "Unknown"})

@app.get('/api/symptoms')
async def get_symptoms():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT name, description FROM symptoms")
    symptoms = cursor.fetchall()
    conn.close()
    return JSONResponse(content={"symptoms": symptoms})

@app.post('/api/profile')
async def create_or_update_profile(user: User):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, age, symptoms) VALUES (?, ?, ?) ON CONFLICT(id) DO UPDATE SET name=excluded.name, age=excluded.age, symptoms=excluded.symptoms", (user.name, user.age, ','.join(user.symptoms)))
    conn.commit()
    conn.close()
    return JSONResponse(content={"status": "Profile updated"})

@app.get('/api/assessments')
async def get_assessments(user_id: int):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT assessment, severity FROM assessments WHERE user_id = ?", (user_id,))
    assessments = cursor.fetchall()
    conn.close()
    return JSONResponse(content={"assessments": assessments})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
