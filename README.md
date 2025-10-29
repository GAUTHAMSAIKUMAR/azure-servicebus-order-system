# Azure Service Bus Order System

This project demonstrates how to integrate **FastAPI**, **MySQL**, and **Azure Service Bus** for an order management system.

## Components
- **main.py** → FastAPI app that sends orders to Service Bus
- **create_resources.py** → Creates topic & subscriptions
- **logging_consumer.py** → Receives messages and logs orders

## Environment Variables
Create a `.env` file with:
