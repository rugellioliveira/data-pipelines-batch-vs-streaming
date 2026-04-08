import json
from confluent_kafka import Consumer

TOPIC = "vendas"

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "grupo-aula",
    "auto.offset.reset": "earliest"
})

# Inscreve o consumer no tópico
consumer.subscribe([TOPIC])

if __name__ == "__main__":
    print("Consumindo eventos... (CTRL+C para parar)")
    try:
        while True:
            msg = consumer.poll(1.0)

            if msg is None:
                continue

            if msg.error():
                print(f"Erro: {msg.error()}")
                continue

            evento = json.loads(msg.value().decode("utf-8"))
            print("Evento recebido:", evento)

    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()