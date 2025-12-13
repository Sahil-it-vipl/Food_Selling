import streamlit as st
import sqlite3
from fpdf import FPDF
import base64
import os

# -------------------- DATABASE --------------------
conn = sqlite3.connect("sales.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS sales(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sandwich INTEGER,
    bhel INTEGER,
    sev_puri INTEGER,
    pani_puri INTEGER,
    db_puri INTEGER
)
""")
conn.commit()

# -------------------- PDF GENERATOR (All Orders in One) --------------------
def generate_pdf_all_orders(rows):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "", 14)

    pdf.cell(200, 10, "All Orders Report", ln=True, align="C")
    pdf.ln(10)

    for r in rows:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(200, 10, f"Order ID {r[0]}", ln=True)

        pdf.set_font("Helvetica", "", 12)
        pdf.cell(200, 10, f"Sandwich: {r[1]}", ln=True)
        pdf.cell(200, 10, f"Bhel: {r[2]}", ln=True)
        pdf.cell(200, 10, f"Sev Puri: {r[3]}", ln=True)
        pdf.cell(200, 10, f"Pani Puri: {r[4]}", ln=True)
        pdf.cell(200, 10, f"DB Puri: {r[5]}", ln=True)
        pdf.ln(5)

    filename = "All_Orders_Report.pdf"
    pdf.output(filename)
    return filename

def get_pdf_download_link(file_path):
    with open(file_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()

    return (
        f'<a href="data:application/pdf;base64,{b64}" '
        f'download="{os.path.basename(file_path)}">Download PDF</a>'
    )

# -------------------- STREAMLIT UI --------------------
st.title("Food Order App (Quantities Only)")

# -------------------- New Order Entry --------------------
st.subheader("Enter New Order Quantities")

col1, col2, col3 = st.columns(3)
qty = {}

with col1:
    qty["Sandwich"] = st.number_input("Sandwich", min_value=0, step=1)
    qty["Sev Puri"] = st.number_input("Sev Puri", min_value=0, step=1)

with col2:
    qty["Bhel"] = st.number_input("Bhel", min_value=0, step=1)
    qty["Pani Puri"] = st.number_input("Pani Puri", min_value=0, step=1)

with col3:
    qty["DB Puri"] = st.number_input("DB Puri", min_value=0, step=1)

if st.button("Submit Order"):
    cur.execute(
        """
        INSERT INTO sales(sandwich, bhel, sev_puri, pani_puri, db_puri)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            qty["Sandwich"],
            qty["Bhel"],
            qty["Sev Puri"],
            qty["Pani Puri"],
            qty["DB Puri"],
        ),
    )
    conn.commit()
    st.success("Order submitted successfully!")

# -------------------- Previous Orders --------------------
st.subheader("Previous Orders")

cur.execute("SELECT * FROM sales ORDER BY id DESC")
rows = cur.fetchall()

for r in rows:
    st.write(
        f"Order ID {r[0]} — "
        f"Sandwich:{r[1]}, "
        f"Bhel:{r[2]}, "
        f"Sev Puri:{r[3]}, "
        f"Pani Puri:{r[4]}, "
        f"DB Puri:{r[5]}"
    )

# -------------------- Generate PDF for All Orders --------------------
if st.button("Generate PDF for All Orders"):
    if rows:
        pdf_file = generate_pdf_all_orders(rows)
        st.success("PDF generated for all orders!")
        st.markdown(get_pdf_download_link(pdf_file), unsafe_allow_html=True)
    else:
        st.warning("No orders found to generate PDF.")
