from kafka import KafkaConsumer
import json, time, httpx

TOPIC_NAME = "order_events"
BOOTSTRAP_SERVERS = "kafka:9092"
GROUP_ID = "payment-service-test"
ORDER_SERVICE_URL = "http://order_service:8000/orders"

def consume_order_events():
    consumer = None

    for i in range(10):
        try:
            consumer = KafkaConsumer(
                TOPIC_NAME,
                bootstrap_servers=BOOTSTRAP_SERVERS,
                auto_offset_reset="earliest",
                enable_auto_commit=False,
                group_id=GROUP_ID,
                value_deserializer=lambda v: json.loads(v.decode("utf-8"))
            )
            print("✅ Connected to Kafka broker!")
            break
        except Exception as e:
            print(f"⚠️ Kafka not ready yet (attempt {i+1}/10). Retrying in 5s...")
            time.sleep(5)

    if consumer is None:
        print("❌ Could not connect to Kafka after 10 attempts.")
        return

    print(f"💳 Payment Service listening on `{TOPIC_NAME}` using group `{GROUP_ID}`...")

    for message in consumer:
        try:
            order = message.value
            print(f"💰 Processing payment for Order {order['order_id']} (${order['total_price']})")

            # ✅ Simulate payment processing
            time.sleep(1)
            print(f"✅ Payment processed for Order {order['order_id']}")

            # ✅ Call Order Service to update order status
            with httpx.Client() as client:
                response = client.put(f"{ORDER_SERVICE_URL}/{order['order_id']}/status",
                                      params={"status": "PAID"})
                if response.status_code == 200:
                    print(f"📦 Order {order['order_id']} marked as PAID in Order Service")
                else:
                    print(f"⚠️ Failed to update order status for {order['order_id']} (HTTP {response.status_code})")

            consumer.commit()

        except Exception as e:
            print(f"❌ Error processing message: {e}")
