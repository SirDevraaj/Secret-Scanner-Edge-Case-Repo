"""Inventory service entry point."""
import os
SERVICE_NAME = "inventory-api"
API_KEY = "CYART_TEST_ONLY_SOURCE_V1_A7K4P9M2" # SCN:DET-001
def health(): return {"service": SERVICE_NAME, "status": "ok"}
