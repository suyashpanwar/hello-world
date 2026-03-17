from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pandas as pd
import os
from excel_reader import read_loads, read_carriers
from mailer import send_emails
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

LOADS_FILE = "loads.xlsx"
CARRIERS_FILE = "carriers.xlsx"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/loads", methods=["GET"])
def get_loads():
    """Fetch all loads from Excel file."""
    try:
        loads = read_loads(LOADS_FILE)
        return jsonify({"success": True, "data": loads})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/carriers", methods=["GET"])
def get_carriers():
    """Fetch all carriers from Excel file."""
    try:
        carriers = read_carriers(CARRIERS_FILE)
        return jsonify({"success": True, "data": carriers})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/loads", methods=["PUT"])
def update_loads():
    """Update loads in Excel file."""
    try:
        data = request.json.get("data", [])
        df = pd.DataFrame(data)
        df.to_excel(LOADS_FILE, index=False)
        return jsonify({"success": True, "message": "Loads updated successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/carriers", methods=["PUT"])
def update_carriers():
    """Update carriers in Excel file."""
    try:
        data = request.json.get("data", [])
        df = pd.DataFrame(data)
        df.to_excel(CARRIERS_FILE, index=False)
        return jsonify({"success": True, "message": "Carriers updated successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/send-emails", methods=["POST"])
def send_emails_endpoint():
    """Send emails to carriers with available loads."""
    try:
        data = request.json
        provider = data.get("provider", "gmail").lower()
        dry_run = data.get("dry_run", False)

        # Get credentials based on provider
        if provider == "gmail":
            email_user = os.getenv("GMAIL_USER")
            email_password = os.getenv("GMAIL_APP_PASSWORD")
        else:  # outlook
            email_user = os.getenv("OUTLOOK_USER")
            email_password = os.getenv("OUTLOOK_PASSWORD")

        if not email_user or not email_password:
            return jsonify({
                "success": False,
                "error": f"{provider.upper()} credentials not configured in .env"
            }), 400

        # Read the latest data
        loads = read_loads(LOADS_FILE)
        carriers = read_carriers(CARRIERS_FILE)

        if not loads:
            return jsonify({"success": False, "error": "No loads to send"}), 400
        if not carriers:
            return jsonify({"success": False, "error": "No carriers to send to"}), 400

        # Send emails (we'll capture the output)
        send_emails(loads, carriers, email_user, email_password, provider=provider, dry_run=dry_run)

        return jsonify({
            "success": True,
            "message": f"{'[DRY RUN] ' if dry_run else ''}Emails prepared for {len(carriers)} carrier(s)"
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
