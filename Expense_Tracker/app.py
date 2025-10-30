import streamlit as st
import pandas as pd

st.title("🏠 Monthly Expense Splitter")

# Use text_input for free input
food = st.text_input("Enter the Food Expense:")
house_rent = st.text_input("Enter the Total Rent:")
grocery = st.text_input("Enter the Grocery Expense:")
light_bill = st.text_input("Enter the Total Light Bill:")
members = st.text_input("Enter the Total Count of Members:")

if st.button("Calculate Total Split"):
    try:
        # Convert inputs to integers
        food = int(food)
        house_rent = int(house_rent)
        grocery = int(grocery)
        light_bill = int(light_bill)
        members = int(members)

        total_per_member = (food + house_rent + grocery + light_bill) / members

        st.success(f"💰 Total Split per Member: ₹{total_per_member:.2f}")

        # Create DataFrame
        data = {
            "Food Expense": [food],
            "House Rent": [house_rent],
            "Grocery": [grocery],
            "Light Bill": [light_bill],
            "Members": [members],
            "Total per Member": [total_per_member]
        }
        df = pd.DataFrame(data)

        # Show table
        st.subheader("📊 Expense Summary")
        st.dataframe(df)

        # Save to Excel and download
        file_name = "Total_bill.xlsx"
        df.to_excel(file_name, index=False)

        with open(file_name, "rb") as f:
            st.download_button("📥 Download Excel File", f, file_name,
                               mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    except ValueError:
        st.error("⚠️ Please enter valid numbers in all fields.")
