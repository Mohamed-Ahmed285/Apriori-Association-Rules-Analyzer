from flask import Flask, request, jsonify, render_template
from mymain import run_apriori 

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/run_apriori", methods=["POST"])
def run_apriori_api():
    data = request.get_json()
    min_support = float(data.get("min_support", 0.6))
    min_confidence = float(data.get("min_confidence", 0.8))


    result = run_apriori(min_support, min_confidence)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
