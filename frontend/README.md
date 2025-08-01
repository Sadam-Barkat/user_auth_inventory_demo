# Frontend - User Auth + Inventory Demo

This is a Streamlit-based frontend application for the User Authentication and Inventory Management system.

## Features

- 🔐 User Authentication (Login/Signup)
- 📦 Complete CRUD operations for inventory items
- 📊 Dashboard with overview metrics
- 🎨 Modern and responsive UI
- 🔒 Secure session management

## Pages

1. **Login/Signup** - User authentication
2. **Dashboard** - Overview and quick actions
3. **Add Item** - Create new inventory items
4. **View Items** - Display all items with delete options
5. **Update Item** - Modify existing items
6. **Delete Item** - Remove items from inventory

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure the backend server is running on `http://localhost:8000`
2. Start the Streamlit application:
```bash
streamlit run app.py
```

3. Open your browser and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

## Usage

1. **First Time Users**: Use the Signup page to create an account
2. **Existing Users**: Login with your email and password
3. **Inventory Management**: After login, you can:
   - Add new items with name, quantity, and description
   - View all your items in an organized list
   - Update item details
   - Delete items (with confirmation)

## Configuration

The application is configured to connect to the backend API at `http://localhost:8000`. If your backend is running on a different URL, update the `API_BASE_URL` variable in `app.py`.

## Security Features

- Session-based authentication
- User-specific data isolation
- Secure password handling
- Input validation and error handling 