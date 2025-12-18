from fpdf import FPDF
import os

# Ensure the directory exists
output_dir = "test_samples"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 10)
        self.cell(0, 10, 'CONFIDENTIAL - SAMPLE STATEMENT', 0, 1, 'R')
        self.ln(5)

def create_pdf(filename, bank_header, customer, fields):
    pdf = PDF()
    pdf.add_page()
    
    # Bank Logo / Header Area
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, bank_header, 0, 1, 'L')
    pdf.ln(5)
    
    # Customer Details
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 5, f"Customer: {customer['name']}", 0, 1)
    pdf.cell(0, 5, f"Address: {customer['addr']}", 0, 1)
    pdf.ln(10)
    
    # Account Summary Section
    pdf.set_font("Arial", 'B', 12)
    pdf.set_fill_color(240, 240, 240)
    pdf.cell(0, 10, "  Account Summary", 1, 1, 'L', fill=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", size=11)
    
    # Write the specific fields required for Regex to work
    for label, value in fields.items():
        # Create a "Label ......... Value" effect
        pdf.cell(90, 8, label, 0, 0)
        pdf.cell(0, 8, value, 0, 1)
        
    # Save
    filepath = os.path.join(output_dir, filename)
    pdf.output(filepath)
    print(f"✅ Created: {filepath}")

# --- 1. HDFC BANK ---
create_pdf(
    "1_HDFC_Sample.pdf", 
    "HDFC BANK CREDIT CARD", 
    {"name": "Rahul Sharma", "addr": "Mumbai, MH"},
    {
        "Statement Date":      "20/11/2025",
        "Payment Due Date":    "10/12/2025",
        "Total Amount Due":    "Rs. 24,500.00",
        "Min. Amount Due":     "Rs. 2,450.00",
        "Card No.":            "XXXX XXXX XXXX 1122"
    }
)

# --- 2. SBI CARD ---
create_pdf(
    "2_SBI_Sample.pdf", 
    "SBI Card Statement", 
    {"name": "Priya Verma", "addr": "Delhi, DL"},
    {
        "Statement Date":      "15 Nov 2025",
        "Pay By":              "05 Dec 2025",
        "Total Dues":          "12,000.50",
        "Min. Amount Due":     "1,200.00",
        "Card Number":         "XXXX XXXX XXXX 9988"  # Regex looks for XXXX patterns
    }
)

# --- 3. ICICI BANK ---
create_pdf(
    "3_ICICI_Sample.pdf", 
    "ICICI Bank Credit Card", 
    {"name": "Amit Patel", "addr": "Ahmedabad, GJ"},
    {
        "Statement Period":    "12-Oct-2025 to 11-Nov-2025",
        "Payment Due Date":    "28-Nov-2025",
        "Total Amount Due":    "45,900.75",
        "Minimum Amount Due":  "4,600.00",
        "Card Number":         "XXXX XXXX XXXX 7744"
    }
)

# --- 4. AXIS BANK ---
create_pdf(
    "4_Axis_Sample.pdf", 
    "AXIS BANK STATEMENT", 
    {"name": "Sneha Reddy", "addr": "Hyderabad, TS"},
    {
        "Statement Date":      "18/11/2025",
        "Payment Due Date":    "08/12/2025",
        "Total Payment Due":   "8,250.00",
        "Min. Amount Due":     "500.00",
        "Card No.":            "4567 8899 1122 3344"
    }
)

# --- 5. AMERICAN EXPRESS ---
create_pdf(
    "5_Amex_Sample.pdf", 
    "American Express Statement", 
    {"name": "Vikram Malhotra", "addr": "Bangalore, KA"},
    {
        "Closing Date":        "22/11/2025",
        "Payment Due Date":    "12/12/2025",
        "New Balance":         "Rs. 1,50,000.00",
        "Minimum Payment Due": "Rs. 10,000.00",
        "Account Ending":      "1-23456",  # Amex often uses 5 digits
        "Card Number":         "XXXX-XXXXXX-21005"
    }
)

print("\n🎉 Success! All 5 sample PDFs are in the 'backend/test_samples' folder.")