# main.py
import os
import json
import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from dotenv import load_dotenv
from azure.servicebus import ServiceBusClient, ServiceBusMessage

load_dotenv()

SERVICE_BUS_CONNECTION_STR = os.getenv("SERVICE_BUS_CONNECTION_STR")
TOPIC_NAME = os.getenv("TOPIC_NAME", "orders-task")

# MySQL Connection
db_config = {
    "host": os.getenv("MYSQL_HOST"),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DB"),
}

app = FastAPI(title="Order Producer - Azure Service Bus + MySQL")

class OrderItem(BaseModel):
    sku: str
    qty: int
    price: float

class Order(BaseModel):
    order_id: str
    customer_email: EmailStr
    items: list[OrderItem]
    total: float

@app.post("/place-order")
def place_order(order: Order):
    """Save order to MySQL and send to Service Bus topic."""
    try:
        # 1️⃣ Save order to MySQL
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO orders (order_id, customer_email, total, status) VALUES (%s, %s, %s, %s)",
            (order.order_id, order.customer_email, order.total, "Pending"),
        )
        conn.commit()
        cursor.close()
        conn.close()

        # 2️⃣ Send to Azure Service Bus
        with ServiceBusClient.from_connection_string(SERVICE_BUS_CONNECTION_STR) as sb_client:
            sender = sb_client.get_topic_sender(TOPIC_NAME)
            with sender:
                msg = ServiceBusMessage(json.dumps(order.dict()))
                msg.application_properties = {"type": "order"}
                sender.send_messages(msg)

        return {"message": "✅ Order placed successfully", "order_id": order.order_id}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to place order: {e}")
