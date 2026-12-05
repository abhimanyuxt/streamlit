
import streamlit as st

st.title("🍽️ RESTAURANT MENU")
st.write("Welcome! Select your favourite cuisine and place your order.")

# Prices of dishes
prices = {
    "Pizza": 250,
    "Pasta": 180,
    "Lasagna": 220,
    "Butter Chicken": 280,
    "Biryani": 180,
    "Dosa": 100,
    "Noodles": 150,
    "Fried Rice": 140,
    "Dim Sum": 200
}

# Cuisine selection
nationality = st.selectbox(
    "Select a cuisine",
    ["Italian", "Indian", "Chinese"]
)

# Menu based on cuisine
if nationality == "Italian":
    st.subheader("Italian Cuisine")
    menu = ["Pizza", "Pasta", "Lasagna"]

elif nationality == "Indian":
    st.subheader("Indian Cuisine")
    menu = ["Butter Chicken", "Biryani", "Dosa"]

elif nationality == "Chinese":
    st.subheader("Chinese Cuisine")
    menu = ["Noodles", "Fried Rice", "Dim Sum"]

# Dish selection
dish = st.multiselect("Select your dishes", menu)

# Quantity
quantity = st.slider("Select quantity per dish", 1, 10, 1)

# Customer feedback
feedback = st.text_input(
    "Any special instructions?",
    placeholder="Less spicy, extra cheese, etc."
)

# Calculate bill
total = sum(prices[item] for item in dish) * quantity

st.divider()

# Place order
if st.button("Place Order"):

    if len(dish) == 0:
        st.warning("Please select at least one dish!")

    else:
        st.success("Order placed successfully!")

        st.subheader("🧾 Your Bill")

        for item in dish:
            st.write(
                f"{item} × {quantity} = ₹{prices[item] * quantity}"
            )

        st.divider()

        st.write(f"Special Instructions: {feedback}")

        st.subheader(f"Total Amount: ₹{total}")
