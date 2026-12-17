# AI Interview Coach 🎯

An AI-powered interview preparation platform that helps students prepare for technical interviews through resume analysis, interview question generation, and answer evaluation.

## 🚀 Features

### 1. Resume Analysis
- Analyzes resume content.
- Identifies technical skills and programming languages.
- Highlights strengths and weaknesses.
- Suggests areas for improvement.

### 2. Interview Question Generator
- Generates interview questions based on job role.
- Supports different experience levels.
- Creates questions based on selected technical skills.

### 3. Answer Evaluation
- Evaluates candidate answers.
- Checks technical correctness and clarity.
- Provides a score out of 10.
- Gives strengths, weaknesses, and improvement suggestions.

## 🛠️ Technologies Used

- Python
- FastAPI
- Streamlit
- Google Gemini API
- HTML / CSS (Streamlit interface)

## 📂 Project Structure

```text
ai-interview-coach/
│
├── backend/
│   ├── main.py
│   ├── llm.py
│   └── prompts.py
│
├── frontend/
│   └── app.py
│
├── .env
├── .gitignore
├── requirements
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-interview-coach
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements
```

### 5. Configure Gemini API

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

## ▶️ Run the Application

### Start the Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

## 🎯 Project Objective

The main objective of this project is to provide students and freshers with an AI-based platform to practice technical interviews, improve their answers, and prepare for job opportunities.

## 👩‍💻 Developed Using

Python | FastAPI | Streamlit | Google Gemini API