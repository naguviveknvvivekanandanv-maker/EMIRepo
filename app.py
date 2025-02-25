from flask import Flask
@app.route("/")
def home():
    return "EMI App"
@app.route("/repayment")
def repayment():
    return "Repayment Details"

if __name__ == "__main__":
    app.run(debug=True)