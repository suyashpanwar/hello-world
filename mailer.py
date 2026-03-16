import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def compose_email(carrier: dict, load: dict) -> str:
    """Compose a plain-text email body for a single load."""
    return f"""Hello {carrier['Carrier Name']},

We have a load available that may interest you. Please find the details below:

  Load ID       : {load['Load ID']}
  Origin        : {load['Origin']}
  Destination   : {load['Destination']}
  Pickup Date   : {load['Pickup Date']}
  Delivery Date : {load['Delivery Date']}
  Weight        : {load['Weight (lbs)']} lbs
  Rate          : ${load['Rate ($)']}

If you are interested or have any questions, please reply to this email.

Best regards,
Freight Team
"""


def send_emails(loads: list[dict], carriers: list[dict], gmail_user: str, gmail_app_password: str, dry_run: bool = False):
    """Send one email per load to every carrier."""
    total = len(loads) * len(carriers)
    print(f"\n{'[DRY RUN] ' if dry_run else ''}Preparing to send {len(loads)} load(s) to {len(carriers)} carrier(s) = {total} email(s).\n")

    if dry_run:
        for load in loads:
            for carrier in carriers:
                print(f"  [DRY RUN] Would send Load '{load['Load ID']}' -> {carrier['Carrier Name']} <{carrier['Email']}>")
        print("\nDry run complete. No emails were sent.")
        return

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(gmail_user, gmail_app_password)
        sent = 0
        for load in loads:
            for carrier in carriers:
                msg = MIMEMultipart()
                msg["From"] = gmail_user
                msg["To"] = carrier["Email"]
                msg["Subject"] = f"Available Load: {load['Load ID']} | {load['Origin']} → {load['Destination']}"
                msg.attach(MIMEText(compose_email(carrier, load), "plain"))
                try:
                    server.sendmail(gmail_user, carrier["Email"], msg.as_string())
                    sent += 1
                    print(f"  ✓ Sent Load '{load['Load ID']}' to {carrier['Carrier Name']} <{carrier['Email']}>")
                except Exception as e:
                    print(f"  ✗ Failed to send Load '{load['Load ID']}' to {carrier['Email']}: {e}")

    print(f"\nDone. {sent}/{total} emails sent.")
