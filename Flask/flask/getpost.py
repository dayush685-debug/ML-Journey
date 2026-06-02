from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/test")
def test():
    return "TEST ROUTE WORKING"

@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        return f"<h1>Hello {name}</h1>"
    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)