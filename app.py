from flask import Flask, request, jsonify
from lib import conta

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run():
    try:
        data = request.get_json()
        finish = int(data.get("finish", 0))
        pausa = int(data.get("sleep", 2))

        report = conta(finish, pausa)

        return jsonify({
            "status": "success",
            "message": "Funzione eseguita correttamente",
            "report": report
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
