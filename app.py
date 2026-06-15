import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS Styling
# --------------------------------------------------
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}

.hero {
    background: linear-gradient(135deg, #2563eb, #1e40af);
    padding: 2rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.product-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    height: 280px;
}

.product-title {
    font-size: 20px;
    font-weight: bold;
    color: #1e293b;
}

.product-price {
    color: #16a34a;
    font-size: 22px;
    font-weight: bold;
    margin-top: 10px;
}

.category-tag {
    background-color: #dbeafe;
    color: #1d4ed8;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 12px;
    display: inline-block;
    margin-bottom: 10px;
}

.footer {
    text-align: center;
    padding: 20px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Sample Product Data
# --------------------------------------------------
products = [
    {
        "name": "Wireless Headphones",
        "price": 2999,
        "category": "Electronics",
        "description": "Premium noise-cancelling headphones with 30-hour battery life."
    },
    {
        "name": "Smart Watch",
        "price": 4999,
        "category": "Electronics",
        "description": "Track fitness, heart rate, and notifications on the go."
    },
    {
        "name": "Running Shoes",
        "price": 3499,
        "category": "Fashion",
        "description": "Lightweight and comfortable shoes for daily workouts."
    },
    {
        "name": "Laptop Backpack",
        "price": 1499,
        "category": "Accessories",
        "description": "Water-resistant backpack with dedicated laptop compartment."
    },
    {
        "name": "Coffee Maker",
        "price": 2599,
        "category": "Home",
        "description": "Brew rich and aromatic coffee in minutes."
    },
    {
        "name": "Bluetooth Speaker",
        "price": 1999,
        "category": "Electronics",
        "description": "Portable speaker with deep bass and crystal-clear sound."
    }
]

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(list(set(p["category"] for p in products)))

selected_category = st.sidebar.selectbox(
    "Filter by Category",
    categories
)

# Shopping Cart Summary (Demo)
st.sidebar.markdown("---")
st.sidebar.subheader("🛒 Shopping Cart")

cart_items = 3
cart_total = 8497

st.sidebar.metric("Items", cart_items)
st.sidebar.metric("Total", f"₹{cart_total}")

# --------------------------------------------------
# Homepage Hero Section
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🛒 MiniStore</h1>
    <h3>Your One-Stop Online Shopping Destination</h3>
    <p>Discover amazing products at unbeatable prices.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Welcome Section
# --------------------------------------------------
st.header("Welcome to MiniStore")

st.write("""
MiniStore is a modern demo e-commerce platform built with Streamlit.
Browse our featured products, explore categories, and enjoy a clean
shopping experience.
""")

# --------------------------------------------------
# Filter Products
# --------------------------------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        product for product in products
        if product["category"] == selected_category
    ]

# --------------------------------------------------
# Featured Products Section
# --------------------------------------------------
st.subheader("⭐ Featured Products")

# Display products using columns
cols = st.columns(3)

for index, product in enumerate(filtered_products):
    with cols[index % 3]:
        st.markdown(f"""
        <div class="product-card">
            <div class="category-tag">{product['category']}</div>
            <div class="product-title">{product['name']}</div>
            <p>{product['description']}</p>
            <div class="product-price">₹{product['price']}</div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            f"Add to Cart",
            key=product["name"]
        )

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("""
<div class="footer">
    © 2026 MiniStore | Built with Streamlit
</div>
""", unsafe_allow_html=True)