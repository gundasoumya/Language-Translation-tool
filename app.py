from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""

    if request.method == "POST":
        text = request.form.get("text")
        source = request.form.get("source")
        target = request.form.get("target")

        url = "https://api.mymemory.translated.net/get"

        try:
            response = requests.get(url, params={
                "q": text,
                "langpair": f"{source}|{target}"
            })

            data = response.json()
            translated_text = data["responseData"]["translatedText"]

        except:
            translated_text = "Translation failed. Check internet."

    return render_template("index.html", translation=translated_text)


if __name__ == "__main__":
    app.run(debug=True)