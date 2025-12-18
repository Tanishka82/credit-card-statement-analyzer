from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
import re
import io

app = FastAPI()

# --- CORS SETUP ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- HELPER FUNCTIONS ---
def find_match(pattern, text):
    """Helper to safely find regex matches"""
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return None

def parse_currency(value_str):
    """Clean currency strings like 'Rs. 1,200.50' or '$1,200' to float 1200.50"""
    if not value_str:
        return 0.0
    try:
        # Remove commas, currency symbols, and whitespace
        clean = re.sub(r'[^\d.]', '', value_str)
        return float(clean)
    except ValueError:
        return 0.0

def extract_data(file_bytes):
    """
    Takes raw file bytes, determines the bank, and extracts data.
    """
    data = {
        "bank_name": "Unknown Bank", 
        "extracted": {
            "total_due": None,
            "due_date": None,
            "min_due": None,
            "card_number": None,
            "statement_period": None
        },
        "analysis": {} 
    }

    try:
        # Open the PDF from memory
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            text = ""
            # Read first 2 pages
            for page in pdf.pages[:2]:
                text += page.extract_text() + "\n"
    except Exception as e:
        return {"error": "Could not read PDF file"}

    # --- BANK IDENTIFICATION & EXTRACTION LOGIC ---
    
    # 1. SAMPLE BANK
    if "Sample credit card statement" in text:
        data["bank_name"] = "Sample Bank (Test)"
        data["extracted"]["total_due"] = find_match(r"New Balance:\s*\$([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Payment Due Date:\s*(\d{1,2}/\d{1,2}/[A-Z]{2})", text)
        data["extracted"]["min_due"] = find_match(r"Minimum Payment:\s*\$([\d,]+)", text)
        data["extracted"]["card_number"] = find_match(r"Account Number:\s*([\d-]+)", text)
        data["extracted"]["statement_period"] = find_match(r"Opening/Closing Date\s+([0-9/X-]+)", text)

    # 2. HDFC BANK
    elif "HDFC BANK" in text:
        data["bank_name"] = "HDFC Bank"
        data["extracted"]["total_due"] = find_match(r"Total Amount Due\s+Rs\.\s*([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Payment Due Date\s+(\d{2}/\d{2}/\d{4})", text)
        data["extracted"]["min_due"] = find_match(r"Min\. Amount Due\s+Rs\.\s*([\d,]+\.\d{2})", text)
        data["extracted"]["card_number"] = find_match(r"Card No\.\s+.*(\d{4})", text)
        data["extracted"]["statement_period"] = find_match(r"Statement Date\s+(\d{2}/\d{2}/\d{4})", text)
    
    # 3. SBI CARD
    elif "SBI Card" in text:
        data["bank_name"] = "SBI Card"
        data["extracted"]["total_due"] = find_match(r"Total Dues\s+([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Pay By\s+(\d{2}\s[A-Za-z]{3}\s\d{2})", text)
        data["extracted"]["min_due"] = find_match(r"Min\. Amount Due\s+([\d,]+\.\d{2})", text)
        data["extracted"]["card_number"] = find_match(r"XXXX\s*XXXX\s*XXXX\s*(\d{4})", text)
        data["extracted"]["statement_period"] = find_match(r"Statement Date\s+(\d{2}\s[A-Za-z]{3}\s\d{2})", text)

    # 4. ICICI BANK
    elif "ICICI Bank" in text or "ICICI BANK" in text:
        data["bank_name"] = "ICICI Bank"
        data["extracted"]["total_due"] = find_match(r"Total Amount Due\s+[:\s]*([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Payment Due Date\s+[:\s]*(\d{2}-[A-Za-z]{3}-\d{4})", text)
        data["extracted"]["min_due"] = find_match(r"Minimum Amount Due\s+[:\s]*([\d,]+\.\d{2})", text)
        data["extracted"]["card_number"] = find_match(r"XXXX\s*XXXX\s*XXXX\s*(\d{4})", text)
        data["extracted"]["statement_period"] = find_match(r"Statement Period\s+[:\s]*(.*)", text)

    # 5. AXIS BANK
    elif "Axis Bank" in text or "AXIS BANK" in text:
        data["bank_name"] = "Axis Bank"
        data["extracted"]["total_due"] = find_match(r"Total Payment Due\s+([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Payment Due Date\s+(\d{2}/\d{2}/\d{4})", text)
        data["extracted"]["min_due"] = find_match(r"Min\. Amount Due\s+([\d,]+\.\d{2})", text)
        data["extracted"]["card_number"] = find_match(r"Card No\.\s+.*(\d{4})", text)
        data["extracted"]["statement_period"] = find_match(r"Statement Date\s+(\d{2}/\d{2}/\d{4})", text)

    # 6. AMERICAN EXPRESS
    elif "American Express" in text or "AMEX" in text:
        data["bank_name"] = "American Express"
        data["extracted"]["total_due"] = find_match(r"New Balance\s+Rs\.\s*([\d,]+\.\d{2})", text)
        data["extracted"]["due_date"] = find_match(r"Payment Due Date\s+(\d{2}/\d{2}/\d{4})", text)
        data["extracted"]["min_due"] = find_match(r"Minimum Payment Due\s+Rs\.\s*([\d,]+\.\d{2})", text)
        data["extracted"]["card_number"] = find_match(r"Account Ending\s+.*(\d{5})", text) # Amex usually uses 5 digits
        data["extracted"]["statement_period"] = find_match(r"Closing Date\s+(\d{2}/\d{2}/\d{4})", text)

    # --- SMART ANALYSIS LOGIC ---
    # Convert extracted strings to numbers for logic and charts
    total_val = parse_currency(data["extracted"]["total_due"])
    min_val = parse_currency(data["extracted"]["min_due"])

    # 1. Health Status Logic
    status = "Stable"
    advice = "Your payments are on track."
    
    if total_val > 50000:
        status = "High Spending"
        advice = "Your balance is high. Consider reducing discretionary expenses."
    
    if min_val > 0 and (total_val - min_val) > 0:
        advice = "Avoid paying just the minimum due to save on interest charges."
        if (min_val / total_val) < 0.1:
            status = "Interest Risk"

    # 2. Chart Data (Used by Recharts in Frontend)
    # If no data found, provide placeholder zeros so app doesn't crash
    remaining = total_val - min_val
    if remaining < 0: remaining = 0

    data["analysis"] = {
        "health_status": status,
        "advice": advice,
        "chart_data": [
            {"name": "Minimum Due", "value": min_val, "fill": "#82ca9d"}, # Green
            {"name": "Remaining Balance", "value": remaining, "fill": "#8884d8"}, # Purple
        ]
    }

    return data

# --- API ENDPOINT ---
@app.post("/upload")
async def upload_statement(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        content = await file.read()
        result = extract_data(content)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))