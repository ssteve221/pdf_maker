import os
import platform

import pdfkit
from flask import Flask, jsonify, make_response, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_pdf_web():
    # 1. Get data from the form
    title = request.form.get("title")
    author = request.form.get("author")
    content = request.form.get("content")
    font_size = request.form.get("font_size", "12")

    # 2. Convert raw data into a structured HTML string for the PDF
    html_content = create_html_structure(title, author, content, font_size)

    # 3. Generate PDF using pdfkit
    pdf = pdfkit.from_string(html_content, False)

    # 4. Create a response that tells the browser to download a file
    response = make_response(pdf)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"attachment; filename={title}.pdf"

    return response


@app.route("/api/generate-pdf", methods=["POST"])
def generate_pdf_api():
    data = request.get_json()

    title = data.get("title", "Untitled")
    author = data.get("author", "Unknown")
    content = data.get("content", "")
    font_size = data.get("font_size", "12")

    html_content = create_html_structure(title, author, content, font_size)

    # Generate PDF
    pdf = pdfkit.from_string(html_content, False)

    response = make_response(pdf)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"attachment; filename={title}.pdf"

    return response


def create_html_structure(title, author, content, font_size):
    formatted_content = content.replace("\n", "<br>")
    return f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: "Helvetica", sans-serif; font-size: {font_size}px; padding: 40px; }}
            h1 {{ text-align: center; color: #333; }}
            .meta {{ text-align: center; color: #666; margin-bottom: 30px; font-style: italic; }}
            .content {{ line-height: 1.6; }}
        </style>
    </head>
    <body>
        <h1>{title}</h1>
        <div class="meta">By: {author}</div>
        <hr>
        <div class="content">
            {formatted_content}
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    # Start the application
    app.run(debug=True, port=5000)
