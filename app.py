import os
from flask import Flask, render_template, request, send_file
from dotenv import load_dotenv
from google import genai

app = Flask(__name__)
load_dotenv()
client = genai.Client()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=f"Generate a CSV with the following description do not return any other text along with it, just the csv STRICTLY: {description}",
        )
        csv_content = response.text
        with open("static/generated.csv", "w") as f:
            f.write(csv_content)
        return send_file(
            os.path.join(app.root_path, "static", "generated.csv"),
            download_name=f"{title}.csv",
            as_attachment=True,
        )
    return render_template("index.html")
