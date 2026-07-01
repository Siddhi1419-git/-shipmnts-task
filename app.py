from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

from routes.document_routes import document_bp
app.register_blueprint(document_bp)

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)