from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello  I am Dharshan from Novintix DevOps Demo"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
