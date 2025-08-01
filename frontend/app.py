import streamlit as st
import requests
import json
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:8000"

# Page configuration
st.set_page_config(
    page_title="User Auth + Inventory Demo",
    page_icon="📦",
    layout="wide"
)

# Initialize session state
if 'user_email' not in st.session_state:
    st.session_state.user_email = None
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Dashboard"

# Persistent authentication using session state with a "remember me" approach
def check_persistent_auth():
    """Check if user should stay logged in"""
    # Check if we have a stored email in session state
    if 'stored_email' in st.session_state and st.session_state.stored_email:
        st.session_state.user_email = st.session_state.stored_email
        st.session_state.authenticated = True
        return True
    return False

# Check persistent auth on page load
if not st.session_state.authenticated:
    check_persistent_auth()

def main():
    st.title("📦 User Auth + Inventory Demo")
    st.markdown("---")
    
    # Sidebar for navigation
    with st.sidebar:
        st.header("Navigation")
        
        if not st.session_state.authenticated:
            st.info("Please login to access inventory features")
            page = st.selectbox("Choose a page", ["Login", "Signup"])
        else:
            st.success(f"Welcome, {st.session_state.user_email}!")
            page = st.selectbox("Choose a page", ["Dashboard", "Add Item", "View Items", "Update Item", "Delete Item"], 
                               index=["Dashboard", "Add Item", "View Items", "Update Item", "Delete Item"].index(st.session_state.current_page))
            
            if st.button("Logout"):
                st.session_state.authenticated = False
                st.session_state.user_email = None
                st.session_state.current_page = "Dashboard"
                # Clear stored email for persistent login
                if 'stored_email' in st.session_state:
                    del st.session_state.stored_email
                st.rerun()
    
    # Update current page when user selects from sidebar
    if st.session_state.authenticated and page != st.session_state.current_page:
        st.session_state.current_page = page
        st.rerun()
    
    # Page routing
    if not st.session_state.authenticated:
        if page == "Login":
            login_page()
        elif page == "Signup":
            signup_page()
    else:
        if st.session_state.current_page == "Dashboard":
            dashboard_page()
        elif st.session_state.current_page == "Add Item":
            add_item_page()
        elif st.session_state.current_page == "View Items":
            view_items_page()
        elif st.session_state.current_page == "Update Item":
            update_item_page()
        elif st.session_state.current_page == "Delete Item":
            delete_item_page()

def login_page():
    st.header("🔐 Login")
    
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        remember_me = st.checkbox("Remember Me", value=True)
        submit = st.form_submit_button("Login")
        
        if submit:
            if email and password:
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/auth/login",
                        json={"email": email, "password": password}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state.authenticated = True
                        st.session_state.user_email = data["email"]
                        st.session_state.current_page = "Dashboard"
                        
                        # Store email for persistent login if "Remember Me" is checked
                        if remember_me:
                            st.session_state.stored_email = data["email"]
                        
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error(f"Login failed: {response.json()['detail']}")
                except Exception as e:
                    st.error(f"Connection error: {str(e)}")
            else:
                st.error("Please fill in all fields")

def signup_page():
    st.header("📝 Signup")
    
    with st.form("signup_form"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submit = st.form_submit_button("Signup")
        
        if submit:
            if username and email and password and confirm_password:
                if password != confirm_password:
                    st.error("Passwords do not match")
                    return
                
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/auth/signup",
                        json={"username": username, "email": email, "password": password}
                    )
                    
                    if response.status_code == 200:
                        st.success("Signup successful! Please login.")
                    else:
                        st.error(f"Signup failed: {response.json()['detail']}")
                except Exception as e:
                    st.error(f"Connection error: {str(e)}")
            else:
                st.error("Please fill in all fields")

def dashboard_page():
    st.header("📊 Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Status", "Authenticated")
    
    with col2:
        st.metric("User", st.session_state.user_email)
    
    with col3:
        try:
            response = requests.get(
                f"{API_BASE_URL}/inventory/items",
                headers={"email": st.session_state.user_email}
            )
            if response.status_code == 200:
                items_count = len(response.json()["items"])
                st.metric("Total Items", items_count)
            else:
                st.metric("Total Items", "Error")
        except:
            st.metric("Total Items", "Error")
    
    st.markdown("---")
    st.subheader("Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("➕ Add New Item"):
            st.session_state.current_page = "Add Item"
            st.rerun()
    
    with col2:
        if st.button("👁️ View All Items"):
            st.session_state.current_page = "View Items"
            st.rerun()
    
    with col3:
        if st.button("🔄 Refresh Data"):
            st.rerun()

def add_item_page():
    st.header("➕ Add New Item")
    
    # Initialize form data in session state
    if 'form_data' not in st.session_state:
        st.session_state.form_data = {"name": "", "quantity": 1, "description": ""}
    
    # Check if we just added an item successfully
    if 'item_added' in st.session_state and st.session_state.item_added:
        st.success("Item added successfully!")
        st.balloons()
        # Clear the success flag
        st.session_state.item_added = False
        # Clear the form data
        st.session_state.form_data = {"name": "", "quantity": 1, "description": ""}
        # Force form to reset by changing form key
        if 'form_key' not in st.session_state:
            st.session_state.form_key = 0
        st.session_state.form_key += 1
    
    with st.form(f"add_item_form_{st.session_state.get('form_key', 0)}"):
        name = st.text_input("Item Name", value=st.session_state.form_data["name"])
        quantity = st.number_input("Quantity", min_value=0, value=st.session_state.form_data["quantity"])
        description = st.text_area("Description (optional)", value=st.session_state.form_data["description"])
        submit = st.form_submit_button("Add Item")
        
        if submit:
            if name and quantity is not None:
                try:
                    item_data = {
                        "name": name,
                        "quantity": int(quantity),
                        "description": description if description else None
                    }
                    
                    response = requests.post(
                        f"{API_BASE_URL}/inventory/add",
                        json=item_data,
                        headers={"email": st.session_state.user_email}
                    )
                    
                    if response.status_code == 200:
                        # Set success flag instead of showing message immediately
                        st.session_state.item_added = True
                        st.rerun()
                    else:
                        st.error(f"Failed to add item: {response.json()['detail']}")
                except Exception as e:
                    st.error(f"Connection error: {str(e)}")
            else:
                st.error("Please fill in required fields")

def view_items_page():
    st.header("👁️ View All Items")
    
    try:
        response = requests.get(
            f"{API_BASE_URL}/inventory/items",
            headers={"email": st.session_state.user_email}
        )
        
        if response.status_code == 200:
            items = response.json()["items"]
            
            if not items:
                st.info("No items found. Add some items to get started!")
                return
            
            # Display items in a table
            st.subheader(f"Total Items: {len(items)}")
            
            for item in items:
                with st.expander(f"📦 {item['name']} (Qty: {item['quantity']})"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**Name:** {item['name']}")
                        st.write(f"**Quantity:** {item['quantity']}")
                        if item.get('description'):
                            st.write(f"**Description:** {item['description']}")
                        st.write(f"**Created by:** {item['created_by']}")
                    
                    with col2:
                        st.write(f"**ID:** `{item['_id']}`")
                        if st.button(f"Delete {item['name']}", key=f"del_{item['_id']}"):
                            delete_response = requests.delete(
                                f"{API_BASE_URL}/inventory/items/{item['_id']}",
                                headers={"email": st.session_state.user_email}
                            )
                            if delete_response.status_code == 200:
                                st.success("Item deleted!")
                                st.rerun()
                            else:
                                st.error("Failed to delete item")
        else:
            st.error(f"Failed to fetch items: {response.json()['detail']}")
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

def update_item_page():
    st.header("🔄 Update Item")
    
    try:
        # Get all items for selection
        response = requests.get(
            f"{API_BASE_URL}/inventory/items",
            headers={"email": st.session_state.user_email}
        )
        
        if response.status_code == 200:
            items = response.json()["items"]
            
            if not items:
                st.info("No items found to update.")
                return
            
            # Item selection
            item_options = {f"{item['name']} (ID: {item['_id']})": item['_id'] for item in items}
            selected_item_key = st.selectbox("Select item to update:", list(item_options.keys()))
            
            if selected_item_key:
                selected_item_id = item_options[selected_item_key]
                
                # Get current item data
                item_response = requests.get(
                    f"{API_BASE_URL}/inventory/items/{selected_item_id}",
                    headers={"email": st.session_state.user_email}
                )
                
                if item_response.status_code == 200:
                    current_item = item_response.json()
                    
                    with st.form("update_item_form"):
                        st.write("**Current Values:**")
                        st.write(f"Name: {current_item['name']}")
                        st.write(f"Quantity: {current_item['quantity']}")
                        st.write(f"Description: {current_item.get('description', 'None')}")
                        
                        st.markdown("---")
                        st.write("**New Values:**")
                        
                        new_name = st.text_input("New Name", value=current_item['name'])
                        new_quantity = st.number_input("New Quantity", min_value=0, value=current_item['quantity'])
                        new_description = st.text_area("New Description", value=current_item.get('description', ''))
                        
                        submit = st.form_submit_button("Update Item")
                        
                        if submit:
                            if new_name and new_quantity is not None:
                                try:
                                    update_data = {
                                        "name": new_name,
                                        "quantity": int(new_quantity),
                                        "description": new_description if new_description else None
                                    }
                                    
                                    update_response = requests.put(
                                        f"{API_BASE_URL}/inventory/items/{selected_item_id}",
                                        json=update_data,
                                        headers={"email": st.session_state.user_email}
                                    )
                                    
                                    if update_response.status_code == 200:
                                        st.success("Item updated successfully!")
                                        st.balloons()
                                    else:
                                        st.error(f"Failed to update item: {update_response.json()['detail']}")
                                except Exception as e:
                                    st.error(f"Connection error: {str(e)}")
                            else:
                                st.error("Please fill in required fields")
                else:
                    st.error("Failed to fetch item details")
        else:
            st.error(f"Failed to fetch items: {response.json()['detail']}")
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

def delete_item_page():
    st.header("🗑️ Delete Item")
    
    try:
        # Get all items for selection
        response = requests.get(
            f"{API_BASE_URL}/inventory/items",
            headers={"email": st.session_state.user_email}
        )
        
        if response.status_code == 200:
            items = response.json()["items"]
            
            if not items:
                st.info("No items found to delete.")
                return
            
            # Item selection
            item_options = {f"{item['name']} (Qty: {item['quantity']})": item['_id'] for item in items}
            selected_item_key = st.selectbox("Select item to delete:", list(item_options.keys()))
            
            if selected_item_key:
                selected_item_id = item_options[selected_item_key]
                
                st.warning("⚠️ This action cannot be undone!")
                
                if st.button("🗑️ Delete Selected Item", type="primary"):
                    try:
                        delete_response = requests.delete(
                            f"{API_BASE_URL}/inventory/items/{selected_item_id}",
                            headers={"email": st.session_state.user_email}
                        )
                        
                        if delete_response.status_code == 200:
                            st.success("Item deleted successfully!")
                            st.balloons()
                            st.rerun()
                        else:
                            st.error(f"Failed to delete item: {delete_response.json()['detail']}")
                    except Exception as e:
                        st.error(f"Connection error: {str(e)}")
        else:
            st.error(f"Failed to fetch items: {response.json()['detail']}")
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

if __name__ == "__main__":
    main() 