from flask import Flask, render_template, request
import cv2
import pytesseract
import os

app = Flask(__name__)

pytesseract.pytesseract.tesseract_cmd = \
r"C:\Program Files\Tesseract-OCR\tesseract.exe"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/extract", methods=["POST"])
def extract():

    file = request.files["image"]

    path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(path)

    image = cv2.imread(path)

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.GaussianBlur(
        gray,
        (5,5),
        0
    )

    gray = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY +
        cv2.THRESH_OTSU
    )[1]

    text = pytesseract.image_to_string(gray)

    with open(
        "output.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(text)

    return render_template(
        "dashboard.html",
        extracted_text=text
    )

if __name__ == "__main__":
    app.run(debug=True)