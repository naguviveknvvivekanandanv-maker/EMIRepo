from flask import Flask
@app.route("/")
def home():
    return "EMI App"
@app.route("/repayment")
def repayment():
    return "Repayment Details"
@app.route("/emiplan")
def emiplan():
    return "EMI Plan "
@app.route("/loan")
def loan():
    return "Loan Details"
@app.route("/contact")
def contact():
    return "Contact Details"
@app.route("/about")
def about():
    return "About Details"
@app.route("/services")
def services():
    return "Services Details"
if __name__ == "__main__":
    app.run(debug=True)