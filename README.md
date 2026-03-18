# AI-Powered Health Diagnosis Chatbot

## Overview
The AI-Powered Health Diagnosis Chatbot is an innovative application designed to provide preliminary health assessments based on user-reported symptoms. By leveraging a simple yet effective AI model, this chatbot offers users a quick and accessible way to gain insights into their health conditions. The application is particularly beneficial for individuals seeking initial guidance on common symptoms before consulting a healthcare professional. The chatbot's intuitive interface allows users to input symptoms and receive an assessment of potential conditions and their severity.

## Features
- **Symptom Input**: Users can input a list of symptoms to receive a health assessment.
- **AI-Driven Diagnosis**: Provides preliminary health assessments based on entered symptoms.
- **User Profile Management**: Users can create and update their profiles, including personal information and symptom history.
- **Symptom Database**: Access a database of common symptoms with descriptions.
- **Responsive Design**: A user-friendly interface that adapts to different devices.
- **Static Pages**: Informative pages about the AI model, contact information, and more.
- **Smooth Navigation**: Easy navigation with smooth scrolling and active link highlighting.

## Tech Stack
| Component         | Technology    |
|-------------------|---------------|
| Backend Framework | FastAPI       |
| Frontend Templating | Jinja2     |
| Web Server        | Uvicorn       |
| Database          | SQLite3       |
| Styling           | CSS (custom)  |
| Scripting         | JavaScript    |

## Architecture
The project is structured to serve a responsive web interface using FastAPI as the backend framework. The backend handles API requests, manages database interactions, and serves HTML templates. The frontend is built with HTML, CSS, and JavaScript, providing a seamless user experience.

### Diagram
```
+------------------+    +------------------+
|  User Interface  |<-->|  FastAPI Backend |
+------------------+    +------------------+
         |                     |
         |                     |
         v                     v
+------------------+    +------------------+
|  HTML Templates  |    |  SQLite Database |
+------------------+    +------------------+
```

## Getting Started

### Prerequisites
- Python 3.11+
- pip
- Docker (optional for containerized deployment)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/ai-powered-health-diagnosis-chatbot-auto.git
   cd ai-powered-health-diagnosis-chatbot-auto
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
To start the application, run:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```
Visit `http://localhost:8000` in your web browser to access the application.

## API Endpoints
| Method | Path                | Description                                  |
|--------|---------------------|----------------------------------------------|
| GET    | /                   | Render the home page                         |
| GET    | /chat               | Render the chat interface                    |
| GET    | /about              | Render the about page                        |
| GET    | /profile            | Render the user profile page                 |
| GET    | /contact            | Render the contact page                      |
| POST   | /api/diagnose       | Diagnose based on symptoms                   |
| GET    | /api/symptoms       | Retrieve list of symptoms                    |
| POST   | /api/profile        | Create or update user profile                |
| GET    | /api/assessments    | Retrieve user assessments                    |

## Project Structure
```
.
├── app.py                # Main application file
├── Dockerfile            # Docker configuration
├── requirements.txt      # Python dependencies
├── start.sh              # Shell script to start the application
├── static/               # Static files (CSS, JS)
│   ├── css/
│   │   └── style.css    # Custom styles
│   └── js/
│       └── main.js      # Client-side scripts
└── templates/            # HTML templates
    ├── about.html
    ├── chat.html
    ├── contact.html
    ├── index.html
    └── profile.html
```

## Screenshots
*Screenshots of the application interface will be placed here.*

## Docker Deployment
To build and run the application using Docker:
```bash
docker build -t ai-health-diagnosis .
docker run -p 8000:8000 ai-health-diagnosis
```

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License.

---
Built with Python and FastAPI.