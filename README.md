# Zecpath AI Recruitment System

## 🚀 Overview
The Zecpath AI Recruitment System is a professional-grade automation platform designed to streamline the hiring process. By leveraging AI, the system handles everything from parsing complex resumes to conducting preliminary candidate screenings and structured interviews.

This project is built with a focus on modularity, scalability, and robust error tracking.

---

## 📂 Project Layout
To maintain a clean separation of concerns, the repository is organized as follows:

* **`data/`**: Stores raw resumes (PDF/Docx) and intermediate data files.
* **`parsers/`**: Logic for extracting text and structured data from various file formats.
* **`ats_engine/`**: The core Applicant Tracking System logic and database interactions.
* **`screening_ai/`**: AI modules for initial candidate evaluation and filtering.
* **`interview_ai/`**: Generative AI tools for conducting and analyzing interviews.
* **`scoring/`**: Mathematical and AI-driven ranking algorithms.
* **`utils/`**: Utility scripts, including a centralized logging system.
* **`tests/`**: A comprehensive suite of automated tests using `pytest`.
* **`logs/`**: Automatically generated log files for debugging and monitoring.

---

## 🛠️ Environment & Setup

### Prerequisites
* **Python:** 3.11 or higher
* **Package Manager:** `pip`

### 1. Initialize Virtual Environment
Isolate project dependencies to avoid conflicts:
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate
