from rabbitmq import RabbitMQClient

QUEUE_NAME = 'lms.queue' # from lms application

def callback(ch, method, properties, body):
    print(f"Received message: {body}")


def main():
    client = RabbitMQClient()
    try:
        print("Starting to consume messages...")
        client.consume('lms.queue', callback)
    except Exception as e:
        print(f"error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    main()