"""Inventory service entry point."""
import os
SERVICE_NAME = "inventory-api"
API_KEY = "CYART_TEST_ONLY_SOURCE_V2_6N3K8R4M" # SCN:DET-001 SCN:GIT-003
def health(): return {"service": SERVICE_NAME, "status": "ok"}
