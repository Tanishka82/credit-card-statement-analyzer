from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'HDFC BANK CREDIT CARD STATEMENT', 0, 1, 'C')
        self.ln(10)

def create_hdfc_statement():
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Mock Customer Info
    pdf.cell(200, 10, txt="Mr. John Doe", ln=1)
    pdf.cell(200, 10, txt="123 MG Road, Bangalore", ln=1)
    pdf.cell(200, 10, txt="Card No. XXXX XXXX XXXX 1234", ln=1)
    pdf.ln(10)
    
    # --- THE IMPORTANT PART (Keywords our Parser looks for) ---
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Summary of Account", ln=1)
    pdf.set_font("Arial", size=12)
    
    # These strings match the Regex in main.py exactly:
    pdf.cell(200, 10, txt="Statement Date      20/12/2024", ln=1)
    pdf.cell(200, 10, txt="Payment Due Date    10/01/2025", ln=1)
    pdf.cell(200, 10, txt="Total Amount Due    Rs. 15,400.50", ln=1)
    pdf.cell(200, 10, txt="Min. Amount Due     Rs. 1,500.00", ln=1)
    
    # Save the file
    pdf.output("sample_hdfc_test.pdf")
    print("PDF Created: sample_hdfc_test.pdf")

if __name__ == "__main__":
    create_hdfc_statement()