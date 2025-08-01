# Frontend Configuration
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

# Streamlit Configuration
STREAMLIT_CONFIG = {
    "page_title": "User Auth + Inventory Demo",
    "page_icon": "📦",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Session State Keys
SESSION_KEYS = {
    "user_email": "user_email",
    "authenticated": "authenticated"
}

# API Endpoints
ENDPOINTS = {
    "auth": {
        "login": "/auth/login",
        "signup": "/auth/signup"
    },
    "inventory": {
        "add": "/inventory/add",
        "get_all": "/inventory/items",
        "get_one": "/inventory/items/{item_id}",
        "update": "/inventory/items/{item_id}",
        "delete": "/inventory/items/{item_id}"
    }
}

# UI Configuration
UI_CONFIG = {
    "success_color": "green",
    "error_color": "red",
    "warning_color": "orange",
    "info_color": "blue"
} 