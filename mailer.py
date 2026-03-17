import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def compose_email(carrier: dict, loads: list[dict]) -> str:
    """Compose a plain-text email body listing all available loads."""
    loads_section = ""
    for i, load in enumerate(loads, 1):
        loads_section += f"""  Load #{i}
  ----------
  Load ID       : {load['Load ID']}
  Origin        : {load['Origin']}
  Destination   : {load['Destination']}
  Pickup Date   : {load['Pickup Date']}
  Delivery Date : {load['Delivery Date']}
  Weight        : {load['Weight (lbs)']} lbs
  Rate          : ${load['Rate ($)']}

"""
    return f"""Hello {carrier['Carrier Name']},

We have {len(loads)} load(s) available that may interest you. Please find the details below:

{loads_section}If you are interested in any of these loads or have questions, please reply to this email.

Best regards,
Freight Team
"""


def send_emails(loads: list[dict], carriers: list[dict], gmail_user: str, gmail_app_password: str, dry_run: bool = False):
    """Send one email per carrier listing all available loads."""
    print(f"\n{'[DRY RUN] ' if dry_run else ''}Preparing to send {len(carriers)} email(s) — one per carrier with all {len(loads)} load(s).\n")

    if dry_run:
        for carrier in carriers:
            print(f"  [DRY RUN] Would send all {len(loads)} loads to {carrier['Carrier Name']} <{carrier['Email']}>")
        print("\nDry run complete. No emails were sent.")
        return

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(gmail_user, gmail_app_password)
        sent = 0
        for carrier in carriers:
            msg = MIMEMultipart()
            msg["From"] = gmail_user
            msg["To"] = carrier["Email"]
            msg["Subject"] = f"Available Loads ({len(loads)} listings) — Freight Team"
            msg.attach(MIMEText(compose_email(carrier, loads), "plain"))
            try:
                server.sendmail(gmail_user, carrier["Email"], msg.as_string())
                sent += 1
                print(f"  ✓ Sent all loads to {carrier['Carrier Name']} <{carrier['Email']}>")
            except Exception as e:
                print(f"  ✗ Failed to send to {carrier['Email']}: {e}")

    print(f"\nDone. {sent}/{len(carriers)} emails sent.")
