from flask import Flask, render_template, request
import os
from openai import OpenAI

app = Flask(__name__)

# OpenAI setup
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 🏠 Home Page
@app.route("/")
def home():
    return render_template("home.html")

# ℹ️ About Page
@app.route("/about")
def about():
    return render_template("about.html")

# 📞 Contact Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# 🤖 Tool Page
@app.route("/tool", methods=["GET", "POST"])
def tool():
    result = ""

    if request.method == "POST":
        business = request.form["business"]
        city = request.form["city"]

        prompt = f"""
You are a professional marketing expert.

Generate content for a {business} in {city}.

Format clearly like this:

Headline:
- ...

Description:
- ...

Instagram Captions:
1. ...
2. ...
3. ...

Do NOT write long paragraphs.
Keep it clean and structured.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )   

        result = response.choices[0].message.content

    return render_template("tool.html", result=result)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)