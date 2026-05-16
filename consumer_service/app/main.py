import os
import json
import pika

from threading import Thread

from .embedding_model import EmbeddingModel
from .vector_db_client import VectorDBClient

import uvicorn
from .retrieval_api import app


MQ_HOST = os.getenv("MESSAGE_QUEUE_HOST", "localhost")

VECTOR_DB_HOST = os.getenv(
    "VECTOR_DB_HOST",
    "localhost"
)

VECTOR_DB_PORT = int(
    os.getenv("VECTOR_DB_PORT", 8000)
)

embedding_model = EmbeddingModel()

vector_db_client = VectorDBClient(
    host=VECTOR_DB_HOST,
    port=VECTOR_DB_PORT
)


def callback(ch, method, properties, body):

    try:

        data = json.loads(body)

        document_id = data["document_id"]

        content = data["content"]

        metadata = {
            "timestamp": data["timestamp"]
        }

        print(f"[CONSUMER] Processing {document_id}")

        embedding = embedding_model.generate_embedding(
            content
        )

        vector_db_client.add_document(
            document_id,
            content,
            embedding,
            metadata
        )

        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:

        print(f"[CONSUMER ERROR] {e}")

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


def start_consumer():

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=MQ_HOST)
    )

    channel = connection.channel()

    channel.queue_declare(queue='document_queue')

    channel.basic_consume(
        queue='document_queue',
        on_message_callback=callback
    )

    print("[CONSUMER] Waiting for messages")

    channel.start_consuming()


if __name__ == "__main__":

    consumer_thread = Thread(
        target=start_consumer
    )

    consumer_thread.start()

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8080
    )