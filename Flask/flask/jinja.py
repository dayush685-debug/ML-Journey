from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    science = int(request.form["science"])
    maths = int(request.form["maths"])
    c = int(request.form["c"])
    datascience = int(request.form["datascience"])

    total = science + maths + c + datascience
    result = "PASSED" if total >= 200 else "FAILED"

    return render_template(
        "result.html",
        total=total,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)