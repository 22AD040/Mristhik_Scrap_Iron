from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

def load_suppliers():
    with open("suppliers.json") as f:
        return json.load(f)

@app.route("/")
def index():
    suppliers = load_suppliers()
    return render_template("index.html", suppliers=suppliers)

@app.route("/supplier/<int:supplier_id>")
def supplier_detail(supplier_id):
    suppliers = load_suppliers()
    supplier = next((s for s in suppliers if s["id"] == supplier_id), None)
    return render_template("supplier.html", supplier=supplier)

@app.route("/api/suppliers")
def api_suppliers():
    return jsonify(load_suppliers())

if __name__ == "__main__":
    app.run(debug=True)
