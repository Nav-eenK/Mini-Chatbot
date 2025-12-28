from flask import Flask, render_template, request
import google.genai as genai
from google.genai import types

app = Flask(__name__)
app.secret_key = "dev-secret-key"


API_KEY = "AIzaSyDxkIe7mOUmRLNr__M_HRLTz7cP40GioSU"

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    if request.method == "POST":
        prompt = request.form.get("question")
        if prompt:
            try:
     
                client = genai.Client(api_key=API_KEY)

                response = client.models.generate_content(
                    model="gemini-2.5-flash",  
                    contents=prompt
                )

    
                answer = response.text

            except Exception as e:
                answer = f"Error: {str(e)}"
    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
