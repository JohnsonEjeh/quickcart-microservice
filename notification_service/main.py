import threading

from fastapi import FastAPI

from kakfa_consumer import consume_payment_events

app = FastAPI()

@app.on_event("startup")
def start_consumer():
    thread = threading.Thread(target=consume_payment_events, daemon=True)
    thread.start()


@app.get("/")
async def root():
    return {"message": "Notification Service has been started and is consuming!"}
