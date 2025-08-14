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

def callback(ch, method, properties, body):
    print(f"Mensagem recebida: {body.decode()}")

channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)

print("Aguardando mensagens. Pressione Ctrl+C para sair...")
channel.start_consuming()
