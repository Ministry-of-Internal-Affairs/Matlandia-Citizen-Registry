from flask import Flask, render_template, request, redirect, url_for
import json
import re

app = Flask(__name__)

# Učitavanje baze
with open("citizens.json", "r", encoding="utf-8") as f:
    citizens = json.load(f)

# Početna stranica
@app.route("/", methods=["GET", "POST"])
def home():

    error = None

    if request.method == "POST":

        registration_number = request.form.get(
            "registration_number", ""
        ).strip()

        citizen_id = request.form.get(
            "citizen_id", ""
        ).strip().upper()

        # Validacija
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

                    # REDIRECT NA DRUGI LINK
                    return redirect(
                        url_for(
                            "verify",
                            citizen_id=citizen_id
                        )
                    )

            error = "IDENTITY NOT VALID"

    return render_template(
        "index.html",
        error=error
    )

# Posebna stranica građanina
@app.route("/verify/<citizen_id>")
def verify(citizen_id):

    for c in citizens:

        if c["citizen_id"] == citizen_id:

            return render_template(
                "verify.html",
                citizen=c
            )

    return "Citizen not found"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)