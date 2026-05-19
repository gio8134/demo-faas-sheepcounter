from flask import Flask, request, jsonify
import os
from datetime import datetime
from kubernetes import client, config
from kubernetes.client.rest import ApiException
app = Flask(__name__)
@app.route("/", methods=['POST'])
def handler():
    data = request.get_json(force=True)
    config.load_incluster_config()
    v1 = client.CoreV1Api()
    timestamp = datetime.now().strftime("%H-%M-%S")
    cmap_name = f"demo-faas-result-cmap--{timestamp}"
    cmap_data = {
        str(k): str(v)
        for k, v in data.items()
    }
    config_map = client.V1ConfigMap(
        metadata=client.V1ObjectMeta(name=cmap_name),
        data=cmap_data
    )
    v1.create_namespaced_config_map(
        namespace=data.get("faas-namespace","default"),
        body=config_map
    )
    return jsonify({
            "status": "success in faas",
            "message": "FAAS eseguita correttamente",
            "data":data
        }), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT", 8080)))
