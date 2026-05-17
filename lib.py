from kubernetes import client, config
from datetime import datetime


def customer_function(data: dict):
    """
    Crea una ConfigMap nel namespace 'default' con nome:
    demo-faas-result-cmap--HH-MM-SS

    I dati del dict vengono salvati nella sezione `data`
    della ConfigMap come stringhe chiave:valore.

    :param data: dizionario ottenuto da JSON input
    :return: nome della ConfigMap creata
    """

    # Se gira dentro un pod Kubernetes
    config.load_incluster_config()

    v1 = client.CoreV1Api()

    timestamp = datetime.now().strftime("%H-%M-%S")
    cmap_name = f"demo-faas-result-cmap--{timestamp}"

    # Kubernetes ConfigMap accetta solo stringhe in `data`
    cmap_data = {
        str(k): str(v)
        for k, v in data.items()
    }

    config_map = client.V1ConfigMap(
        metadata=client.V1ObjectMeta(name=cmap_name),
        data=cmap_data
    )

    v1.create_namespaced_config_map(
        namespace="default",
        body=config_map
    )

    print(f"ConfigMap creata: {cmap_name}")

    return cmap_name


