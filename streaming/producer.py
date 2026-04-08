import json
import time
import random
from datetime import datetime
from confluent_kafka import Producer

TOPIC = "vendas"

producer = Producer({"bootstrap.servers": "localhost:9092"})

def gerar_evento():
    clientes = ["Ana", "Carlos", "Fernanda"]
    produtos = ["Notebook", "Mouse", "Teclado"]
    return {
        "ts": datetime.utcnow().isoformat(),
        "cliente": random.choice(clientes),
        "produto": random.choice(produtos),
        "valor": random.randint(50, 5000),
    }

def delivery_report(err, msg):
    if err is not None:
        print(f"Falha ao entregar: {err}")
    else:
        print(f"Enviado para {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")

if __name__ == "__main__":
    while True:
        evento = gerar_evento()

        # Publica o evento no Kafka (como bytes)
        producer.produce(
            TOPIC,
            json.dumps(evento).encode("utf-8"),
            callback=delivery_report
        )

        # Processa callbacks de entrega
        producer.poll(0)

        # Simula eventos chegando continuamente
        time.sleep(2)