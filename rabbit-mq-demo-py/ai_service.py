import pika
import json
import time # Added for a small delay to demonstrate continuous operation

# ---------------------------------------------------------
# 🤖 AI LOGIC (Simple Math Operations)
# ---------------------------------------------------------

def perform_math_operations(data):
    """Performs simple math operations on two numbers."""
    number1 = data.get("number1", 0)
    number2 = data.get("number2", 0)

    # Introduce a small delay to simulate processing time
    time.sleep(1) 

    return {
        "number1": number1,
        "number2": number2,
        "sum": number1 + number2,
        "difference": number1 - number2,
        "product": number1 * number2,
        "aiStatus": "Math operations completed successfully"
    }

# ---------------------------------------------------------
# 📡 RABBITMQ SETUP - LONG-RUNNING SERVICE
# ---------------------------------------------------------

def main():
    RABBITMQ_HOST = "localhost"
    INPUT_QUEUE = "rabbitmq-input-queue"
    OUTPUT_QUEUE = "rabbitmq-output-queue"
    EXCHANGE_NAME = "rabbitmq-demo-exchange" # Still used for the input queue
    INPUT_ROUTING_KEY = "input.key" # Changed key to be more specific

    connection = None
    try:
        # 1. Connection and channel
        print(f"Connecting to RabbitMQ at {RABBITMQ_HOST}...")
        connection = pika.BlockingConnection(pika.ConnectionParameters(RABBITMQ_HOST))
        channel = connection.channel()

        # 2. Declare exchange and queues
        channel.exchange_declare(exchange=EXCHANGE_NAME, exchange_type='topic', durable=True)
        channel.queue_declare(queue=INPUT_QUEUE, durable=True)
        channel.queue_declare(queue=OUTPUT_QUEUE, durable=True)

        # 3. BINDING: ONLY the INPUT_QUEUE is bound to the exchange.
        # This service will ONLY receive messages sent with the INPUT_ROUTING_KEY.
        channel.queue_bind(exchange=EXCHANGE_NAME, queue=INPUT_QUEUE, routing_key=INPUT_ROUTING_KEY)

        # -----------------------------------------------------
        # Callback function for new messages
        # -----------------------------------------------------
        def on_message_received(ch, method, properties, body):
            print("\n===== NEW REQUEST RECEIVED =====")
            
            # 1. Decode and Process Request
            received_data = json.loads(body.decode())
            print(f"Input: {received_data}")

            processed_result = perform_math_operations(received_data)

            # 2. Publish Result directly to the dedicated OUTPUT_QUEUE
            # We use basic_publish and specify the OUTPUT_QUEUE as the routing_key (default exchange)
            # OR we can publish directly to a fanout exchange that the client listens to.
            # Here, we publish to the default exchange with the queue name as the routing key.
            ch.basic_publish(
                exchange='', # Publish to the default (no-name) exchange
                routing_key=OUTPUT_QUEUE, # Route directly to the OUTPUT_QUEUE
                body=json.dumps(processed_result)
            )

            # 3. Acknowledge the input message
            ch.basic_ack(delivery_tag=method.delivery_tag)

            print("===== RESPONSE SENT =====")
            print(f"Output: {processed_result}")
            print("==========================\n")

        # -----------------------------------------------------
        # Start consuming messages
        # -----------------------------------------------------
        # We use manual acknowledgment (auto_ack=False) for reliability
        channel.basic_consume(
            queue=INPUT_QUEUE,
            on_message_callback=on_message_received,
            auto_ack=False 
        )

        print(f"AI Service is now listening continuously for new messages on {INPUT_QUEUE}...")
        channel.start_consuming()  # This waits for new messages indefinitely

    except pika.exceptions.AMQPConnectionError as e:
        print(f"❌ Connection Error: Could not connect to RabbitMQ. Ensure it is running at {RABBITMQ_HOST}.")
        print(e)
    except KeyboardInterrupt:
        print("AI Service stopped manually.")
    finally:
        if connection and connection.is_open:
            connection.close()
            print("Connection closed.")

if __name__ == "__main__":
    main()