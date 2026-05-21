from flask import Flask, render_template, request
import json
import re

app = Flask(__name__)

# Učitavanje baze građana
with open("citizens.json", "r", encoding="utf-8") as f:
    citizens = json.load(f)

@app.route("/", methods=["GET", "POST"])
def index():

    citizen = None
    error = None

    if request.method == "POST":

        registration_number = request.form.get("registration_number", "").strip()
        citizen_id = request.form.get("citizen_id", "").strip().upper()

        # Validacija formata
        reg_valid = re.fullmatch(r"\d{9}", registration_number)
        cid_valid = re.fullmatch(r"MTL-\d{6}", citizen_id)

        if not reg_valid or not cid_valid:
            error = "INVALID FORMAT"

        else:

            for c in citizens:

                if (
                    c["registration_number"] == registration_number
                    and c["citizen_id"] == citizen_id
                ):
                    citizen = c
                    break

            if citizen is None:
                error = "IDENTITY NOT VALID"

    return render_template(
        "index.html",
        citizen=citizen,
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)