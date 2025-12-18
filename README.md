# 💳 FinParser.ai - Intelligent Credit Card Statement Analyzer

![Project Status](https://img.shields.io/badge/Status-Complete-success)
![Tech Stack](https://img.shields.io/badge/Stack-React%20%7C%20FastAPI%20%7C%20Tailwind-blue)

**FinParser.ai** is a full-stack financial tool designed to parse unstructured PDF credit card statements, extract key financial metrics, and visualize spending habits via an interactive dashboard. 

Unlike simple regex scripts, this solution offers a **production-ready architecture** with a modern UI, smart health analysis, and multi-bank support.

-----

## 🚀 Key Features

* **🏦 Multi-Bank Support:** Custom parsing logic for **HDFC, SBI, ICICI, Axis, and American Express**.
* **📊 Interactive Dashboard:** Visualizes "Minimum Due vs. Total Balance" using interactive charts.
* **🧠 Smart Financial Health:** AI-logic analyzes your payment status and provides financial advice (e.g., "High Interest Risk").
* **📂 Drag & Drop Upload:** Modern, user-friendly file uploader with validation.
* **⬇️ CSV Export:** Instantly download extracted data for use in Excel/Google Sheets.
* **🔒 Privacy First:** All processing happens locally in memory; no sensitive financial data is stored on disk.

-----

## 🛠️ Tech Stack

### **Frontend (Client)**
* **Framework:** React 18 (Vite)
* **Styling:** Tailwind CSS (Glassmorphism UI)
* **Visualization:** Recharts (Data visualization)
* **Icons:** Lucide React

### **Backend (Server)**
* **Framework:** FastAPI (Python)
* **Parsing Engine:** `pdfplumber` + Custom Regex Patterns
* **Server:** Uvicorn (ASGI)

-----

## 📂 Project Structure

```bash
Credit-Card-Analyzer/
├── Sample_Statement_Files/  # ⬅️ USE THESE PDFS TO TEST THE APP
│   ├── 1_HDFC_Sample.pdf
│   ├── 2_SBI_Sample.pdf
│   ├── ...
├── backend/                 # FastAPI Server
│   ├── main.py              # Core logic & API endpoints
│   ├── create_test_data.py  # Script to generate dummy PDFs
│   └── requirements.txt     # Python dependencies
├── frontend/                # React Application
│   ├── src/                 # Components & Logic
│   └── tailwind.config.js   # Styling Config
└── README.md
-----

⚡ Setup & Run Instructions
Follow these steps to run the application locally.

Step 1: Start the Backend
The backend runs on http://127.0.0.1:8000.

cd backend

# 1. Create virtual environment (Recommended)
python -m venv venv

# 2. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Server
python -m uvicorn main:app --reload
-----

Step 2: Start the Frontend
The frontend runs on http://localhost:5173.

# Open a new terminal
cd frontend

# 1. Install Node modules
npm install

# 2. Start the development server
npm run dev
-----

🧪 How to Test (Demo Guide)
Since real credit card statements are private, I have included Generated Test Samples that match real-world bank formats.

Open the App at http://localhost:5173.

Go to the Sample_Statement_Files folder in this project.

Drag & Drop 1_HDFC_Sample.pdf (or any other bank file) into the upload box.

Observe Results:

The "Health Score" badge updates based on the extracted data.

The Pie Chart visualizes the payment split.

Click "Export CSV" to save the data.
-----

🔮 Future Improvements
If this were a production application, the following features would be added:

OCR Integration: To support scanned/image-based PDFs (using Tesseract or AWS Textract).

User Authentication: Allowing users to save historical statements and track trends over months.

Password Support: Handling encrypted/password-protected PDFs.
-----

Author
Submitted as part of the Full Stack Developer Assignment.