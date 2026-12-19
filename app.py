from flask import Flask, render_template, request
from mortgage import calculate_payment, total_payment, overpayment

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    form = {"amount": "3000000", "rate": "12", "years": "20"}
    if request.method == "POST":
        form = {k: request.form.get(k, "") for k in ("amount", "rate", "years")}
        try:
            amount = float(form["amount"])
            rate = float(form["rate"])
            years = int(form["years"])
            payment = calculate_payment(amount, rate, years)
            result = {
                "payment": round(payment, 2),
                "total": round(total_payment(amount, rate, years), 2),
                "overpayment": round(overpayment(amount, rate, years), 2),
            }
        except (ValueError, TypeError) as exc:
            error = str(exc)
    return render_template("index.html", form=form, result=result, error=error)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
