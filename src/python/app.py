"""Inventory service entry point."""
import os
SERVICE_NAME = "inventory-api"
API_KEY = os.environ.get("API_KEY", "")
def health(): return {"service": SERVICE_NAME, "status": "ok"}
