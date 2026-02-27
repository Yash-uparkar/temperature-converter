import streamlit as st
import sqlite3

# ---------------- DATABASE ----------------
conn = sqlite3.connect("temperature.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    input_temp REAL,
    conversion TEXT,
    result REAL
)
""")
conn.commit()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Temperature Converter",
    page_icon="🌡",
    layout="centered"
)

# ---------------- THEMES ----------------
themes = {
    "Pastel Blue": {
        "bg": "#E8F1FA",
        "text": "#1F3C88",
        "button": "#A7C7E7"
    },
    "Pastel Green": {
        "bg": "#EAF7EF",
        "text": "#1E5631",
        "button": "#A8D5BA"
    }
}

# ---------------- THEME SELECT ----------------
st.sidebar.title("🎨 Theme")
theme_name = st.sidebar.radio("Choose Theme", themes.keys())
theme = themes[theme_name]

# ---------------- CUSTOM CSS ----------------
st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {theme['bg']};
        color: {theme['text']};
    }}
    div.stButton > button {{
        background-color: {theme['button']};
        color: black;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- UI ----------------
st.title("🌡 Temperature Converter")

temp = st.number_input(
    "Enter Temperature",
    step=0.1,
    format="%.2f"
)

conversion = st.radio(
    "Select Conversion",
    ("Celsius ➝ Fahrenheit", "Fahrenheit ➝ Celsius")
)

if st.button("Convert"):
    if conversion == "Celsius ➝ Fahrenheit":
        result = (temp * 9/5) + 32
    else:
        result = (temp - 32) * 5/9

    st.success(f"Result: {result:.2f}")

    cursor.execute(
        "INSERT INTO history (input_temp, conversion, result) VALUES (?, ?, ?)",
        (temp, conversion, result)
    )
    conn.commit()

# ---------------- HISTORY ----------------
st.subheader("📜 Conversion History")

cursor.execute("SELECT * FROM history")
rows = cursor.fetchall()

if rows:
    for row in rows:
        st.write(f"**{row[2]}** | Input: {row[1]} | Result: {row[3]:.2f}")
else:
    st.info("No history available")

# ---------------- DELETE HISTORY ----------------
if st.button("🗑 Delete History"):
    cursor.execute("DELETE FROM history")
    conn.commit()
    st.warning("History deleted successfully")