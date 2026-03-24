import streamlit as st
from recommender import recommend_laptops

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="LapGuide", layout="centered")

# ------------------ SESSION STATE ------------------
if "started" not in st.session_state:
    st.session_state.started = False

# ------------------ WELCOME SCREEN ------------------
if not st.session_state.started:
    st.title("💻 LapGuide")
    st.subheader("Your Smart Laptop Advisor")

    st.write("Find the best laptop based on your needs and budget.")

    if st.button("Start"):
        st.session_state.started = True

# ------------------ MAIN APP ------------------
else:
    st.title("💻 LapGuide - Laptop Recommendation System")

    # Profession Selection
    profession = st.selectbox(
        "Select Your Profession",
        ["Student", "Teacher", "Office Worker"]
    )

    # Budget Input
    budget = st.number_input(
        "Enter Your Budget (₹)",
        min_value=30000,
        max_value=200000,
        step=5000
    )

    # Recommendation Button
    if st.button("Recommend Laptops"):
        results = recommend_laptops(budget, profession)

        st.write("")

        # Important Note (your idea 🔥)
        st.warning(
            "⚠️ High-performance laptops are usually heavier and may have lower battery life."
        )

        if results.empty:
            st.error("No laptops found within your budget 😢")
        else:
            for i, row in results.iterrows():
               for idx, (i, row) in enumerate(results.iterrows(), start=1):
               
                st.subheader(f"#{idx} {row['Brand']} {row['Model']}")

                st.write(f"💰 Price: ₹{row['Price']}")
                st.write(f"⚙️ Processor: {row['Processor']}")
                st.write(f"🧠 RAM: {row['RAM']}GB")
                st.write(f"💾 Storage: {row['Storage']}GB")
                st.write(f"🎮 GPU: {row['GPU']}")

                # Display info
                display_text = f"{row['Display']} inch"
                if row["Display"] == 15.6:
                    display_text += " ⭐ Recommended"

                st.write(f"🖥️ Display: {display_text}")
                st.write(f"⚖️ Weight: {row['Weight']} kg")

                # Pros & Cons
                st.write("✅ Pros:")
                if "RTX" in row["GPU"]:
                    st.write("- Good for performance and gaming")
                if row["RAM"] >= 16:
                    st.write("- Smooth multitasking")

                st.write("❌ Cons:")
                if row["Weight"] > 2:
                    st.write("- Slightly heavy")
                else:
                    st.write("- Limited high-end performance")

                reason = ""

                if profession == "Student":
                    reason = "Good performance laptop suitable for coding, multitasking and learning."
                elif profession == "Teacher":
                    reason = "Lightweight and efficient laptop suitable for daily teaching tasks."
                else:
                    reason = "Balanced laptop for office work with good performance and portability."

                st.info(f"💡 {reason}")

                st.markdown("---")