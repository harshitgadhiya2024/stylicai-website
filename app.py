import requests
from operations.mongo_operation import mongoOperation
from operations.mail_sending import emailOperation
from utils.constant import constant_dict
import os, json, re
from flask import (Flask, render_template, request, flash, session, send_file, jsonify, send_from_directory, url_for)
from flask_cors import CORS
import uuid
from werkzeug.utils import secure_filename, redirect
from utils.html_format import htmlOperation
from functools import wraps
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config["SECRET_KEY"] = constant_dict.get("secreat_key")
UPLOAD_FOLDER = 'static/uploads/'

@app.route("/", methods=["GET", "POST"])
def home():
    try:
        return render_template("index.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in home route: {str(e)}")
        return redirect("/")

@app.route("/contact-us", methods=["GET", "POST"])
def contact():
    try:
        if request.method=="POST":
            firstname = request.form.get("firstName")
            lastname = request.form.get("lastName")
            email = request.form.get("email")
            phone = request.form.get("phone")
            company = request.form.get("company")
            inquiryType = request.form.get("inquiryType")
            subject = request.form.get("subject")
            message = request.form.get("message")
            mapping_dict = {
                "firstname": firstname,
                "lastname": lastname,
                "email": email,
                "phone": phone,
                "company": company,
                "inquirytype": inquiryType,
                "subject": subject,
                "message": message,
                "status": "pending",
                "created_at": datetime.utcnow()
            }
            print(mapping_dict)
            mongoOperation().insert_data_from_coll("website_contact", mapping_dict)
            flash("Our representative contact you soon...", "success")
            return redirect("/contact-us")
        else:
            return render_template("contact.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in contact us route: {str(e)}")
        return redirect("/contact-us")

@app.route("/about-us", methods=["GET", "POST"])
def about():
    try:
        return render_template("about.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in about us route: {str(e)}")
        return redirect("/about-us")

@app.route("/privacy-policy", methods=["GET", "POST"])
def privacy_policy():
    try:
        return render_template("privacy-policy.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in privacy policy route: {str(e)}")
        return redirect("/privacy-policy")


@app.route("/pricing", methods=["GET", "POST"])
def pricing():
    try:
        return render_template("pricing.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in pricing route: {str(e)}")
        return redirect("/pricing")

@app.route("/terms-and-condition", methods=["GET", "POST"])
def terms_condition():
    try:
        return render_template("terms-and-condition.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in terms-and-condition route: {str(e)}")
        return redirect("/terms-and-condition")

@app.route("/cancellation-refund-policy", methods=["GET", "POST"])
def cancellation_refund_policy():
    try:
        return render_template("refund.html")

    except Exception as e:
        print(f"{datetime.now()}: Error in cancellation-refund-policy route: {str(e)}")
        return redirect("/cancellation-refund-policy")


@app.route("/news-letter", methods=["GET", "POST"])
def news_letter():
    try:
        email = request.form.get("email", "")
        mongoOperation().insert_data_from_coll("news_letter", {"email": email})
        flash("Thank you for subscribing..", "success")
        return redirect("/")

    except Exception as e:
        print(f"{datetime.now()}: Error in news letter route: {str(e)}")
        return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)