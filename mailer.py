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


def send_emails(loads: list[dict], carriers: list[dict], email_user: str, email_password: str, provider: str = "gmail", dry_run: bool = False):
    """Send one email per carrier listing all available loads."""
    print(f"\n{'[DRY RUN] ' if dry_run else ''}Preparing to send {len(carriers)} email(s) via {provider.upper()} — one per carrier with all {len(loads)} load(s).\n")

    if dry_run:
        for carrier in carriers:
            print(f"  [DRY RUN] Would send all {len(loads)} loads to {carrier['Carrier Name']} <{carrier['Email']}>")
        print("\nDry run complete. No emails were sent.")
        return

    # Select SMTP server based on provider
    smtp_config = {
        "gmail": {"host": "smtp.gmail.com", "port": 465},
        "outlook": {"host": "smtp-mail.outlook.com", "port": 587}
    }

    if provider.lower() not in smtp_config:
        print(f"Error: Unsupported email provider '{provider}'. Use 'gmail' or 'outlook'.")
        return

    config = smtp_config[provider.lower()]
    use_ssl = provider.lower() == "gmail"

    try:
        if use_ssl:
            server = smtplib.SMTP_SSL(config["host"], config["port"])
        else:
            server = smtplib.SMTP(config["host"], config["port"])
            server.starttls()

        server.login(email_user, email_password)
        sent = 0
        for carrier in carriers:
            msg = MIMEMultipart()
            msg["From"] = email_user
            msg["To"] = carrier["Email"]
            msg["Subject"] = f"Available Loads ({len(loads)} listings) — Freight Team"
            msg.attach(MIMEText(compose_email(carrier, loads), "plain"))
            try:
                server.sendmail(email_user, carrier["Email"], msg.as_string())
                sent += 1
                print(f"  ✓ Sent all loads to {carrier['Carrier Name']} <{carrier['Email']}>")
            except Exception as e:
                print(f"  ✗ Failed to send to {carrier['Email']}: {e}")

        server.quit()
        print(f"\nDone. {sent}/{len(carriers)} emails sent.")
    except Exception as e:
        print(f"Error: Failed to connect to {provider.upper()} SMTP server: {e}")
