from fastapi import FastAPI
import threading
from kafka_consumer import consume_order_events

app = FastAPI(title="QuickCart Payment Service")

@app.on_event("startup")
def start_consumer():
    """Run the Kafka consumer in a background thread."""
    thread = threading.Thread(target=consume_order_events, daemon=True)
    thread.start()

@app.get("/")
def root():
    return {"message": "Payment Service is running and listening for order events."}
