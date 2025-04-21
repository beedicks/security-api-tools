import requests
from datetime import datetime, timedelta, UTC
from fpdf import FPDF

# URL for the Have I Been Pwned API to pull list of all known data breaches #
url = "https://haveibeenpwned.com/api/v3/breaches"

# GET request to the HIBP API adds custom header #
response = requests.get(url, headers={"User-Agent": "YOUR_APP_NAME"})

if not response.ok:
    print("Error fetching data:", response.status_code)
    exit()

# Parses the JSON data from the API to list all breach dictionaries #
breaches = response.json()

# Current UTC date and calculates the date 30 days ago #
today = datetime.now(UTC)
thirty_days_ago = today - timedelta(days=30)

# Builds empty list to store breaches that have been added in the last 30 days #
recent_breaches = []

for breach in breaches:
    added_date_str = breach.get("AddedDate", "")
    if added_date_str:
        added_date = datetime.strptime(added_date_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        if added_date >= thirty_days_ago:
            recent_breaches.append({
                "Name": breach["Name"],
                "Domain": breach["Domain"],
                "BreachDate": breach["BreachDate"],
                "AddedDate": added_date_str,
                "DataClasses": breach["DataClasses"],
                "Description": breach["Description"]
            })

# Checks for recent breaches and prints details about them if found #
if not recent_breaches:
    print("No breaches found in the last 30 days.")
else:
    print("ALERT: Breaches in the Last 30 Days:\n")
    for breach in recent_breaches:
        print(f"Name: {breach['Name']}")
        print(f"Domain: {breach['Domain']}")
        print(f"Breach Date: {breach['BreachDate']}")
        print(f"Added to HIBP: {breach['AddedDate']}")
        print(f"Data Exposed: {', '.join(breach['DataClasses'])}")
        print(f"Summary: {breach['Description'][:150]}...")
        print("-" * 50)

# Function to sanitize text for PDF (removes unsupported characters) #
def clean_text(text):
    return text.encode('latin-1', errors='replace').decode('latin-1')

if recent_breaches:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="CTI Report: Breaches in the Last 30 Days", ln=True, align="C")
    pdf.ln(10)

    # Parses through the recent breaches and writes formatted breach info to PDF #
    for breach in recent_breaches:
        pdf.multi_cell(0, 10, clean_text(f"""
Name: {breach['Name']}
Domain: {breach['Domain']}
Breach Date: {breach['BreachDate']}
Added to HIBP: {breach['AddedDate']}
Data Exposed: {', '.join(breach['DataClasses'])}
Summary: {breach['Description'][:300]}...
        """))
        pdf.ln()

    # Filename with the current date and saves the PDF #
    filename = f"hibp_breach_report_{today.strftime('%Y-%m-%d')}.pdf"
    pdf.output(filename)
    print(f"\nPDF report saved as: {filename}")
