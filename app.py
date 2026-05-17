from flask import Flask, request, jsonify
import os
from lib import customer_function

app = Flask(__name__)

@app.route("/", methods=['POST'])
def home():
    data = {}
    try:
        data = request.get_json(force=True)
    except:
        data = { "errore-faas":"nessun parametro ricevuto"}
    customer_result = customer_function(data)
    return jsonify({
            "status": "success in faas",
            "message": "Funzione eseguita correttamente",
            "data":data
        }), 200

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8080))
    )
