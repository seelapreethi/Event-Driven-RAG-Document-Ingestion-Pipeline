import os
import time
import json
import pika

from datetime import datetime

MQ_HOST = os.getenv("MESSAGE_QUEUE_HOST", "localhost")

RAW_DOCS_DIR = os.getenv(
    "RAW_DOCS_DIR",
    "/app/data/raw_documents"
)

processed_files = set()


def create_connection():
    return pika.BlockingConnection(
        pika.ConnectionParameters(host=MQ_HOST)
    )


def publish_document(channel, document_id, content):

    message = {
        "document_id": document_id,
        "content": content,
        "timestamp": datetime.utcnow().isoformat()
    }

    channel.basic_publish(
        exchange='',
        routing_key='document_queue',
        body=json.dumps(message)
    )

    print(f"[PRODUCER] Published {document_id}")


def scan_documents(channel):

    global processed_files

    for filename in os.listdir(RAW_DOCS_DIR):

        if filename.endswith((".txt", ".md")):

            if filename not in processed_files:

                filepath = os.path.join(
                    RAW_DOCS_DIR,
                    filename
                )

                with open(filepath, "r", encoding="utf-8") as file:
                    content = file.read()

                document_id = os.path.splitext(filename)[0]

                publish_document(
                    channel,
                    document_id,
                    content
                )

                processed_files.add(filename)


def main():

    connection = create_connection()

    channel = connection.channel()

    channel.queue_declare(queue='document_queue')

    print("[PRODUCER] Watching for documents...")

    while True:

        try:
            scan_documents(channel)
            time.sleep(5)

        except KeyboardInterrupt:
            print("Stopping producer...")
            break

        except Exception as e:
            print(f"Producer Error: {e}")
            time.sleep(5)


if __name__ == "__main__":
    main()