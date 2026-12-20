
import streamlit as st
import sqlite3
from pypdf import PdfReader
from google import genai

st.set_page_config(
    page_title="CampusMate AI",
    page_icon="🎓",
    layout="wide"
)

# Database connection
conn = sqlite3.connect("campus.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    deadline TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue TEXT,
    department TEXT,
    status TEXT
)
""")

conn.commit()

# Sidebar
st.sidebar.markdown("""
    <div style="
        background: linear-gradient(135deg, #123456, #2874A6);
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        color: white;">
        <h2>🎓 CampusMate AI</h2>
        <p>Smart Campus Assistant</p>
    </div>
""", unsafe_allow_html=True)

st.sidebar.write("")

st.sidebar.markdown("### 📌 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "AI Chatbot",
        "PDF Assistant",
        "Assignment Manager",
        "Campus Navigator",
        "Complaint Management"
    ]
)

st.sidebar.divider()

st.sidebar.success("🟢 System Active")

st.sidebar.caption("CampusMate AI | Version 1.0")




# Home
if page == "Home":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #123456, #2874A6);
            padding: 35px;
            border-radius: 15px;
            text-align: center;
            color: white;">
            <h1>🎓 CampusMate AI</h1>
            <h3>Your Smart Campus Assistant</h3>
            <p>Making College Life Smarter and Easier!</p>
        </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.success("👋 Welcome! How can I help you today?")

    st.subheader("📊 Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Modules", "5")
    col2.metric("Platform Status", "Active")
    col3.metric("Student Support", "24/7")

    st.divider()

    st.subheader("🚀 Available Services")

    col1, col2 = st.columns(2)

    with col1:
        st.info("💬 **AI Chatbot**\n\nAsk your college-related questions.")
        st.info("📄 **PDF Assistant**\n\nUpload and read PDF documents.")
        st.info("📅 **Assignment Manager**\n\nManage your assignment deadlines.")

    with col2:
        st.info("📍 **Campus Navigator**\n\nExplore college locations.")
        st.info("📋 **Complaint Management**\n\nSubmit your campus complaints.")

    st.divider()

    st.markdown(
        "<center>🎓 CampusMate AI | Smart Campus Assistant</center>",
        unsafe_allow_html=True
    )
    
# AI Chatbot
elif page == "AI Chatbot":

    st.title("💬 CampusMate AI Chatbot")
    st.write("Ask me anything about your college!")

    question = st.text_input("Ask your question")

    if st.button("Send"):

        if question.strip():

            try:
                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"]
                )

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=(
                        "You are CampusMate AI, a helpful "
                        "college student assistant. Answer "
                        "clearly and simply. Question: "
                        + question
                    )
                )

                st.success(response.text)

            except Exception:
                st.error(
                    "Unable to get a response. "
                    "Please check the API configuration."
                )

        else:
            st.warning("Please enter a question.")




# PDF Assistant
elif page == "PDF Assistant":

    st.title("📄 Smart PDF Assistant")

    file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    if file:

        reader = PdfReader(file)

        text = ""

        for page_data in reader.pages:
            text += page_data.extract_text() or ""

        st.success("PDF uploaded successfully!")

        st.subheader("Extracted Text")

        st.text_area(
            "PDF Content",
            text,
            height=300
        )


# Assignment Manager
elif page == "Assignment Manager":

    st.title("📅 Assignment Manager")

    title = st.text_input("Assignment Name")
    deadline = st.date_input("Deadline")

    if st.button("Save Assignment"):

        if title.strip():

            cur.execute(
                "INSERT INTO assignments (title, deadline) VALUES (?, ?)",
                (title, str(deadline))
            )

            conn.commit()

            st.success("Assignment saved successfully!")

        else:
            st.warning("Enter assignment name.")

    st.subheader("Your Assignments")

    data = cur.execute(
        "SELECT * FROM assignments"
    ).fetchall()

    for item in data:
        st.write(f"📌 {item[1]} - Deadline: {item[2]}")
        
# Campus Navigator
elif page == "Campus Navigator":

    st.title("📍 Campus Navigator")

    location = st.selectbox(
        "Choose a location",
        [
            "Library",
            "Computer Lab",
            "Principal Office",
            "Canteen",
            "Classroom"
        ]
    )

    campus_info = {
        "Library": "📚 Library\n\nYou can read books, borrow books and study here.",
        "Computer Lab": "💻 Computer Lab\n\nYou can practice programming and use computers here.",
        "Principal Office": "🏢 Principal Office\n\nYou can contact the administration for official matters.",
        "Canteen": "🍽️ Canteen\n\nYou can buy food and refreshments here.",
        "Classroom": "🏫 Classroom\n\nYou can attend lectures and check your department timetable here."
    }

    st.success("Selected Location: " + location)
    st.info(campus_info[location])



# Complaint Management
elif page == "Complaint Management":

    st.title("📋 Campus Complaint Management")

    issue = st.text_area("Describe your complaint")

    department = st.selectbox(
        "Select Department",
        [
            "IT Department",
            "Administration",
            "Library",
            "Maintenance"
        ]
    )

    if st.button("Submit Complaint"):

        if issue.strip():

            cur.execute(
                """INSERT INTO complaints
                (issue, department, status)
                VALUES (?, ?, ?)""",
                (issue, department, "Pending")
            )

            conn.commit()

            st.success("Complaint submitted successfully!")

        else:
            st.warning("Please enter your complaint.")

    st.subheader("Complaint History")

    data = cur.execute(
        "SELECT * FROM complaints"
    ).fetchall()

    for item in data:
        st.write(
            f"#{item[0]} | {item[1]} | "
            f"{item[2]} | Status: {item[3]}"
        )
