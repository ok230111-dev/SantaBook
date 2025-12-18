from flask import Flask, render_template, request
import smtplib
import os
from dotenv import load_dotenv

app = Flask(__name__)

# Завантажуємо змінні з .env
load_dotenv()
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        name = request.form.get("name")
        text = request.form.get("text")
        email = request.form.get("email")

        if not name or not text or not email:
            return "Помилка: не всі поля заповнені", 400

        # Формуємо лист
        subject = "Лист до Санти"
        body = (
            f"Шановні Батьки, ваша дитина {name} написала нам на сайт 'Letter-to-Santa':\n\n{text}\n\n"
            "Ми дуже раді, що ваша дитина написала нам, бо це допомагає вам дізнатися, "
            "що вона хоче, не руйнуючи святкову магію.\n\n"
            "З найкращими побажаннями, ваша Канцелярія Миколая 🎅"
        )
        message = f"Subject: {subject}\nTo: {email}\nFrom: {EMAIL_ADDRESS}\nMIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\n\n{body}"

        # Надсилаємо email
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, email, message.encode('utf-8'))
            server.quit()
        except Exception as e:
            print("Помилка SMTP:", e)
            return f"Помилка при відправці листа: {e}", 500

        return render_template('thanks.html')

    return render_template('upload.html')


@app.route("/thanks")
def thanks():
    return render_template('thanks.html')


if __name__ == "__main__":
    app.run(debug=True)
