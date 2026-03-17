import argparse
import os
from dotenv import load_dotenv
from excel_reader import read_loads, read_carriers
from mailer import send_emails

load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="Send load details to carriers via email.")
    parser.add_argument("--loads", default="loads.xlsx", help="Path to loads Excel file")
    parser.add_argument("--carriers", default="carriers.xlsx", help="Path to carriers Excel file")
    parser.add_argument("--provider", default="gmail", choices=["gmail", "outlook"], help="Email provider (gmail or outlook)")
    parser.add_argument("--dry-run", action="store_true", help="Preview emails without sending")
    args = parser.parse_args()

    # Get credentials based on provider
    provider = args.provider.lower()
    if provider == "gmail":
        email_user = os.getenv("GMAIL_USER")
        email_password = os.getenv("GMAIL_APP_PASSWORD")
    else:  # outlook
        email_user = os.getenv("OUTLOOK_USER")
        email_password = os.getenv("OUTLOOK_PASSWORD")

    if not args.dry_run and (not email_user or not email_password):
        print(f"Error: {provider.upper()}_USER and {provider.upper()}_PASSWORD must be set in your .env file.")
        print("Copy .env.example to .env and fill in your credentials.")
        return

    print(f"Reading loads from: {args.loads}")
    loads = read_loads(args.loads)
    print(f"  → {len(loads)} load(s) found.")

    print(f"Reading carriers from: {args.carriers}")
    carriers = read_carriers(args.carriers)
    print(f"  → {len(carriers)} carrier(s) found.")

    send_emails(loads, carriers, email_user, email_password, provider=provider, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
