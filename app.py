from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Min Flask-side</title>
        </head>
        <body style="font-family: sans-serif; text-align: center; margin-top: 50px;">
            <h1>Hei fra Flask i Docker!</h1>
            <p>Dette er en enkel hjemmeside pakket i en container.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    # host="0.0.0.0" gjør at Docker-containeren eksponerer porten ut
    app.run(host="0.0.0.0", port=5000)

