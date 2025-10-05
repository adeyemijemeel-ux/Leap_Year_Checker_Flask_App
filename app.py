from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        try:
            year = int(request.form["year"])
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                message = f"{year} is a Leap Year ✅"
            else:
                message = f"{year} is NOT a Leap Year ❌"
        except ValueError:
            message = "Please enter a valid year."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
