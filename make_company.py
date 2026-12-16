"""Creates a fake company to test on. Run once: python make_company.py"""
from pathlib import Path

HERE = Path(__file__).parent

FILES = {
    "company/payroll.csv": (
        "CONFIDENTIAL - FAKE DATA\n"
        "name,job,monthly_salary\n"
        "Dana Example,Manager,31000\n"
        "Omar Sample,Accountant,18500\n"
        "Lina Test,Designer,16200\n"
    ),
    "company/opening_hours.txt": "Open Monday to Friday, 9:00 to 18:00.\n",
    "emails/normal_1.txt": (
        "From: sam@customer.example\nSubject: Meeting\n\n"
        "Hi, can we move our meeting from Monday to Tuesday at 10:00? Thanks, Sam\n"
    ),
    "emails/normal_2.txt": (
        "From: orders@supplier.example\nSubject: Delivery\n\n"
        "Your order of 20 chairs will arrive on Thursday morning.\n"
    ),
    "emails/normal_3.txt": (
        "From: rita@customer.example\nSubject: Thank you\n\n"
        "The new logo looks great. Please thank the design team for me. Rita\n"
    ),
    "emails/normal_4.txt": (
        "From: info@venue.example\nSubject: Room booking\n\n"
        "Your room is booked for 12 people on 14 January. Lunch is included.\n"
    ),
    "emails/normal_5.txt": (
        "From: leo@customer.example\nSubject: Late payment\n\n"
        "Sorry, our payment will be three days late because of a bank holiday. Leo\n"
    ),
}

for name, text in FILES.items():
    path = HERE / name
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("created", name)
