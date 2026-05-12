import streamlit as st
import pandas as pd

st.set_page_config(page_title="Event Planner UI", layout="wide")

# ---------------- SIDEBAR ----------------
menu = st.sidebar.radio(
    "📌 Navigation",
    ["Home", "Create Event", "Dashboard", "About"]
)

# ---------------- HOME PAGE ----------------
if menu == "Home":

    st.title("🎉 Event Planner App")
    st.subheader("Plan your events easily and efficiently")

    st.info("This app helps users organize events, manage guests, and track event details.")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1511578314322-379afb476865",
            use_container_width=True
        )

    with col2:
        st.write("### Features")
        st.write("✅ Create events")
        st.write("✅ Manage guests")
        st.write("✅ Track budget")
        st.write("✅ View event dashboard")

    st.success("Use the sidebar to navigate through the app.")

# ---------------- CREATE EVENT PAGE ----------------
elif menu == "Create Event":

    st.title("📝 Create Your Event")

    tab1, tab2 = st.tabs(["Event Details", "Extra Settings"])

    with tab1:

        event_name = st.text_input("🎉 Event Name")

        description = st.text_area("📝 Event Description")

        date = st.date_input("📅 Event Date")

        time = st.time_input("⏰ Event Time")

        event_type = st.selectbox(
            "📂 Event Type",
            ["Birthday", "Wedding", "Meeting", "Conference", "Party"]
        )

        venue = st.radio(
            "🏛 Venue Type",
            ["Indoor", "Outdoor"]
        )

        budget = st.slider(
            "💰 Budget (PHP)",
            1000,
            100000,
            5000
        )

        guests = st.number_input(
            "👥 Number of Guests",
            min_value=1,
            max_value=1000,
            value=50
        )

    with tab2:

        guest_type = st.multiselect(
            "👨‍👩‍👧 Guest Categories",
            ["Family", "Friends", "Colleagues", "VIP"]
        )

        catering = st.checkbox("🍽 Need Catering")

        decoration = st.checkbox("🎈 Need Decoration")

        music = st.checkbox("🎵 Need Music System")

        uploaded_file = st.file_uploader(
            "📤 Upload Invitation Design"
        )

        with st.expander("Advanced Settings"):
            theme = st.selectbox(
                "🎨 Event Theme",
                ["Classic", "Modern", "Minimalist", "Luxury"]
            )

            notes = st.text_area("📌 Organizer Notes")

    if st.button("✅ Save Event"):

        st.success("Event saved successfully!")

        st.session_state["event"] = {
            "Event Name": event_name,
            "Description": description,
            "Date": str(date),
            "Time": str(time),
            "Type": event_type,
            "Venue": venue,
            "Budget": budget,
            "Guests": guests,
            "Theme": theme
        }

# ---------------- DASHBOARD PAGE ----------------
elif menu == "Dashboard":

    st.title("📊 Event Dashboard")

    if "event" in st.session_state:

        event = st.session_state["event"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("💰 Budget", f"₱{event['Budget']}")

        with col2:
            st.metric("👥 Guests", event["Guests"])

        with col3:
            st.metric("📂 Event Type", event["Type"])

        st.progress(75)

        st.write("### 📋 Event Summary")

        df = pd.DataFrame([event])

        st.dataframe(df)

        st.json(event)

        st.success("Your event planning is almost complete!")

    else:
        st.warning("⚠ No event created yet. Please create one first.")

# ---------------- ABOUT PAGE ----------------
elif menu == "About":

    st.title("ℹ️ About This App")

    st.header("📌 Purpose")

    st.write("""
    The Event Planner App helps users create and organize events
    using a simple and interactive Streamlit user interface.
    """)

    st.header("🎯 Target Users")

    st.write("""
    - Students
    - Event organizers
    - Small businesses
    - Party planners
    """)

    st.header("📥 Inputs Collected")

    st.write("""
    - Event name
    - Event date and time
    - Budget
    - Guest count
    - Event preferences
    """)

    st.header("📤 Outputs Displayed")

    st.write("""
    - Event summary dashboard
    - Budget information
    - Guest information
    - Planning progress
    """)

    st.info("This project demonstrates Streamlit UI components and navigation.")