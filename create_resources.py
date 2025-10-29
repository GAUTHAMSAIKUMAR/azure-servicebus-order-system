# create_resources.py
import os
from azure.servicebus.management import ServiceBusAdministrationClient
from azure.core.exceptions import ResourceNotFoundError
from dotenv import load_dotenv

load_dotenv()

SERVICE_BUS_CONNECTION_STR = os.getenv("SERVICE_BUS_CONNECTION_STR")
TOPIC_NAME = "orders-task"
SUBSCRIPTIONS = ["inventory-sub", "payment-sub", "shipping-sub", "logging-sub"]

admin = ServiceBusAdministrationClient.from_connection_string(SERVICE_BUS_CONNECTION_STR)

def ensure_resources():
    try:
        try:
            admin.get_topic(TOPIC_NAME)
            print(f"Topic exists: {TOPIC_NAME}")
        except ResourceNotFoundError:
            admin.create_topic(TOPIC_NAME)
            print(f"Created topic: {TOPIC_NAME}")

        for sub in SUBSCRIPTIONS:
            try:
                admin.get_subscription(TOPIC_NAME, sub)
                print(f"Subscription exists: {sub}")
            except ResourceNotFoundError:
                admin.create_subscription(TOPIC_NAME, sub)
                print(f"Created subscription: {sub}")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    ensure_resources()
    print(" Resources created successfully.")
