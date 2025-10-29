# logging_consumer.py
import os, json, sys
from dotenv import load_dotenv
from azure.servicebus import ServiceBusClient

# Load environment variables
load_dotenv(dotenv_path=r"C:\Users\gauth\assignment-project\service_bus\.env")

SERVICE_BUS_CONNECTION_STR = os.getenv("SERVICE_BUS_CONNECTION_STR")
TOPIC_NAME = os.getenv("TOPIC_NAME", "orders-task")
SUBSCRIPTION_NAME = "logging-sub"
LOG_FILE = "orders_log.txt"  # ✅ output file

if not SERVICE_BUS_CONNECTION_STR:
    print("❌ SERVICE_BUS_CONNECTION_STR not found. Check your .env file path!")
    sys.exit(1)

print(f"✅ Connection string loaded successfully.")
print(f"🔹 Topic: {TOPIC_NAME}")
print(f"🔹 Subscription: {SUBSCRIPTION_NAME}")
print(f"📝 Log File: {LOG_FILE}")
print("🔔 Waiting for messages...\n")

def append_to_log(order):
    """Append order info to text log file"""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"Order ID: {order['order_id']} | Customer: {order['customer_email']} | Total: ₹{order['total']}\n")

def run_consumer():
    try:
        with ServiceBusClient.from_connection_string(SERVICE_BUS_CONNECTION_STR) as sb_client:
            receiver = sb_client.get_subscription_receiver(
                topic_name=TOPIC_NAME,
                subscription_name=SUBSCRIPTION_NAME
            )
            with receiver:
                for msg in receiver:
                    try:
                        order = json.loads(b"".join(b for b in msg.body).decode("utf-8"))
                        print(f"✅ Logged Order ID: {order['order_id']} | Total ₹{order['total']}")
                        
                        # ✅ Write to file
                        append_to_log(order)

                        receiver.complete_message(msg)
                    except Exception as e:
                        print("⚠️ Error while processing message:", e)
                        receiver.dead_letter_message(msg)
    except KeyboardInterrupt:
        print("\n🛑 Consumer stopped manually.")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    run_consumer()
