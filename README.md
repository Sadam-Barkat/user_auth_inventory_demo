# User Auth + Inventory Demo

A complete full-stack application demonstrating user authentication and inventory management with FastAPI backend and Streamlit frontend.

## 🏗️ Project Structure

```
user_auth_inventory_demo/
├── backend/                 # FastAPI Backend
│   ├── main.py             # FastAPI application entry point
│   ├── models.py           # Pydantic models
│   ├── db.py              # Database configuration
│   ├── utils.py           # Utility functions
│   ├── requirements.txt   # Backend dependencies
│   └── routes/            # API routes
│       ├── auth_routes.py    # Authentication endpoints
│       └── inventory_routes.py # Inventory CRUD endpoints
└── frontend/              # Streamlit Frontend
    ├── app.py             # Main Streamlit application
    ├── config.py          # Configuration settings
    ├── run.py             # Startup script
    ├── requirements.txt   # Frontend dependencies
    └── README.md          # Frontend documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- MongoDB database
- pip package manager

### 1. Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Set up environment variables (create .env file)
echo "MONGODB_URI=mongodb://localhost:27017" > .env
echo "DATABASE_NAME=inventory_demo" >> .env

# Start the backend server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
pip install -r requirements.txt

# Start the frontend application
streamlit run app.py
# OR use the startup script
python run.py
```

### 3. Access the Application

- **Backend API**: http://localhost:8000
- **Frontend UI**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs

## 📋 Features

### Backend (FastAPI)
- ✅ User authentication (signup/login)
- ✅ Password hashing with bcrypt
- ✅ MongoDB integration
- ✅ Complete CRUD operations for inventory
- ✅ JWT-like authentication with email headers
- ✅ Input validation with Pydantic models

### Frontend (Streamlit)
- ✅ Modern, responsive UI
- ✅ User authentication interface
- ✅ Complete inventory management
- ✅ Real-time data updates
- ✅ Session management
- ✅ Error handling and validation

### Inventory CRUD Operations
- ✅ **Create**: Add new inventory items
- ✅ **Read**: View all items and individual items
- ✅ **Update**: Modify existing items
- ✅ **Delete**: Remove items with confirmation

## 🔧 API Endpoints

### Authentication
- `POST /auth/signup` - User registration
- `POST /auth/login` - User login

### Inventory Management
- `POST /inventory/add` - Add new item
- `GET /inventory/items` - Get all items
- `GET /inventory/items/{item_id}` - Get specific item
- `PUT /inventory/items/{item_id}` - Update item
- `DELETE /inventory/items/{item_id}` - Delete item

## 🛠️ Configuration

### Backend Environment Variables
Create a `.env` file in the `backend` directory:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=inventory_demo
```

### Frontend Configuration
The frontend is configured to connect to `http://localhost:8000` by default. You can modify this in `frontend/config.py` or set the `API_BASE_URL` environment variable.

## 🔒 Security Features

- Password hashing with bcrypt
- User-specific data isolation
- Input validation and sanitization
- Session-based authentication
- Secure API endpoints

## 📱 Usage

1. **First Time Setup**:
   - Start the backend server
   - Start the frontend application
   - Create an account using the signup page

2. **Daily Usage**:
   - Login with your credentials
   - Use the dashboard to manage inventory
   - Add, view, update, or delete items as needed

## 🐛 Troubleshooting

### Common Issues

1. **Connection Error**: Make sure both backend and frontend are running
2. **Database Error**: Ensure MongoDB is running and accessible
3. **Port Conflicts**: Check if ports 8000 and 8501 are available

### Logs
- Backend logs are displayed in the terminal where uvicorn is running
- Frontend logs are available in the Streamlit interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License. 