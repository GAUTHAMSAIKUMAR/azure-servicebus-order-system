## 🧾 Order Processing System using Azure Service Bus and FastAPI

### 📘 Overview

This project demonstrates a **decoupled order processing architecture** using **Azure Service Bus (Topic & Subscriptions)** and **FastAPI**.
It simulates a real-world **e-commerce order pipeline**, enabling reliable, asynchronous communication between multiple microservices — such as **Inventory**, **Payment**, **Shipping**, and **Logging** — through a topic-based messaging system.

---

## ⚙️ Features

✅ **Azure Service Bus Integration** – Topic-based messaging for distributed processing
✅ **MySQL Database** – Stores order records securely
✅ **FastAPI REST API** – Simple `/place-order` endpoint for testing
✅ **Asynchronous Logging Consumer** – Receives and logs order messages
✅ **Environment Configuration** – Managed via `.env` file
✅ **Scalable Microservice Pattern** – Each subscription can be extended independently

---

## 🧠 Architecture Flow

1. A client sends an order request to the **FastAPI** endpoint `/place-order`.
2. The order details are saved in the **MySQL** database.
3. The same order message is sent to the **Azure Service Bus topic** (`orders-task`).
4. Each **subscription** (Inventory, Payment, Shipping, Logging) receives a copy.
5. The **Logging Consumer** logs all order messages into `orders_log.txt`.

---

## 🧰 Tech Stack

| Component          | Technology                                |
| ------------------ | ----------------------------------------- |
| Backend Framework  | FastAPI                                   |
| Messaging System   | Azure Service Bus (Topic & Subscriptions) |
| Database           | MySQL                                     |
| Language           | Python                                    |
| Environment Config | python-dotenv                             |
| Logging            | File-based logging (`orders_log.txt`)     |

---

## 📂 Project Structure

```
service_bus/
│
├── main.py                # FastAPI app (order producer)
├── logging_consumer.py    # Logs order messages from Azure Service Bus
├── create_resources.py    # Creates topic & subscriptions on Azure
├── .env                   # Environment variables (not pushed to GitHub)
├── orders_log.txt         # Logs of processed orders
└── requirements.txt       # Python dependencies
```

---

## ⚡ Environment Variables (`.env`)

Create a `.env` file in your root folder with:

```
SERVICE_BUS_CONNECTION_STR=xxxx
TOPIC_NAME=orders-task

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=xxxx
MYSQL_DB=order_system
```

---

## 🧩 Database Setup

Run the following SQL in MySQL:

```sql
CREATE DATABASE order_system;
USE order_system;

CREATE TABLE orders (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_email VARCHAR(100),
    total DECIMAL(10,2),
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🚀 How to Run the Project

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Create Service Bus resources

```bash
python create_resources.py
```

### 3️⃣ Run the FastAPI producer

```bash
uvicorn main:app --reload
```

### 4️⃣ Run the consumer

```bash
python logging_consumer.py
```

---

## 🧪 Testing via Postman

**Endpoint:**
`POST http://127.0.0.1:8000/place-order`

**Sample JSON Body:**

```json
{
  "order_id": "ORD3001",
  "customer_email": "arun@example.com",
  "items": [
    {"sku": "TSHIRT-001", "qty": 2, "price": 799.00},
    {"sku": "JEANS-002", "qty": 1, "price": 1499.00}
  ],
  "total": 3097.00
}
```

**Expected Response:**

```json
{
  "message": "✅ Order placed successfully",
  "order_id": "ORD3001"
}
```

✅ Check:

* MySQL → new order record
* `orders_log.txt` → new log entry
* Logging console → message received

---

## 🧱 Future Enhancements

* Add separate consumers for **inventory**, **payment**, and **shipping**
* Introduce **DLQ handling** for failed messages
* Add **authentication & JWT tokens** for the API
* Enable **Azure Functions** for serverless processing


