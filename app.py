"""Local Flask interface for the password policy demo."""

from flask import Flask, abort, render_template, request

from demo import MAX_LENGTH, MIN_LENGTH, check_password

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        password = request.form.get("password")
        if password is None:
            abort(400)
        result = check_password(password)

    return render_template(
        "index.html",
        result=result,
        min_length=MIN_LENGTH,
        max_length=MAX_LENGTH,
    ), {"Cache-Control": "no-store"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
