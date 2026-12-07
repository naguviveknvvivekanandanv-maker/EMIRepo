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
if __name__ == "__main__":
    app.run(debug=True)