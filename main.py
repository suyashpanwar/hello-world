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
    parser.add_argument("--dry-run", action="store_true", help="Preview emails without sending")
    args = parser.parse_args()

    gmail_user = os.getenv("GMAIL_USER")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not args.dry_run and (not gmail_user or not gmail_app_password):
        print("Error: GMAIL_USER and GMAIL_APP_PASSWORD must be set in your .env file.")
        print("Copy .env.example to .env and fill in your credentials.")
        return

    print(f"Reading loads from: {args.loads}")
    loads = read_loads(args.loads)
    print(f"  → {len(loads)} load(s) found.")

    print(f"Reading carriers from: {args.carriers}")
    carriers = read_carriers(args.carriers)
    print(f"  → {len(carriers)} carrier(s) found.")

    send_emails(loads, carriers, gmail_user, gmail_app_password, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
