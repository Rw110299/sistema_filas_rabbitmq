import os
import pika
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("RABBITMQ_HOST")
port = int(os.getenv("RABBITMQ_PORT"))
user = os.getenv("RABBITMQ_USER")
password = os.getenv("RABBITMQ_PASSWORD")
queue_name = os.getenv("QUEUE_NAME")

credentials = pika.PlainCredentials(user, password)
connection = pika.BlockingConnection(pika.ConnectionParameters(host=host, port=port, credentials=credentials))
channel = connection.channel()

channel.queue_declare(queue=queue_name)

message = "Olá, esta é uma mensagem da fila!"
channel.basic_publish(exchange='', routing_key=queue_name, body=message)
print(f"Mensagem enviada: {message}")

connection.close()
