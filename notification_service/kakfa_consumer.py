from kafka import KafkaConsumer
import json, time

TOPIC_NAME = "payment_events"
BOOTSTRAP_SERVERS = "kafka:9092"
GROUP_ID = "notification-service"

def consume_payment_events():
    consumer = None
    for i in range(10):
        try:
            consumer = KafkaConsumer(
                TOPIC_NAME,
                bootstrap_servers=BOOTSTRAP_SERVERS,
                auto_offset_reset="earliest",
                enable_auto_commit=True,
                group_id=GROUP_ID,
                value_deserializer=lambda v: json.loads(v.decode("utf-8"))
            )
            print("✅ Notification Service connected to Kafka broker!")
            break
        except Exception:
            print(f"⚠️ Kafka not ready yet (attempt {i+1}/10). Retrying in 5s...")
            time.sleep(5)

    if consumer is None:
        print("❌ Could not connect to Kafka after 10 attempts.")
        return

    print(f"📨 Notification Service listening on `{TOPIC_NAME}`...")

    for message in consumer:
        event = message.value
        # ✅ Mock email/SMS sending
        print(f"📧 Email sent to {event['user']}: "
              f'Your payment for "{event["product_name"]}" (${event["total_price"]}) has been confirmed!')
