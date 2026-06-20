from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        account = request.form["account"]
        pin = request.form["pin"]

        if account == "123456789" and pin == "1234":
            return redirect(url_for("dashboard"))
        else:
            return render_template(
                "index.html",
                error="Invalid Account Number or PIN"
            )

    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/balance")
def balance():
    return render_template("balance.html")


@app.route("/transaction")
def transaction():
    return render_template("transaction.html")


@app.route("/withdraw")
def withdraw():
    return "<script>alert('Withdraw feature coming soon!');window.location='/dashboard';</script>"


@app.route("/deposit")
def deposit():
    return "<script>alert('Deposit feature coming soon!');window.location='/dashboard';</script>"


@app.route("/logout")
def logout():
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)