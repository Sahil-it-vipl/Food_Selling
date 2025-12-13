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
        order_id = r[0]
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(200, 10, f"Order ID {order_id}", ln=True)
        pdf.set_font("Helvetica", "", 12)
        pdf.cell(200, 10, f"Sandwich: {r[1]}", ln=True)
        pdf.cell(200, 10, f"Bhel: {r[2]}", ln=True)
        pdf.cell(200, 10, f"Sev Puri: {r[3]}", ln=True)
        pdf.cell(200, 10, f"Pani Puri: {r[4]}", ln=True)
        pdf.cell(200, 10, f"Dahi Batata Puri: {r[5]}", ln=True)
        pdf.ln(5)

    filename = "All_Orders_Report.pdf"
    pdf.output(filename)
    return filename

def generate_pdf_all_orders(rows):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)

    pdf.cell(200, 10, "All Orders Report", ln=True, align="C")
    pdf.ln(5)

    pdf.set_font("Helvetica", "", 12)

    # Grand totals
    total_sandwich = 0
    total_bhel = 0
    total_sev = 0
    total_pani = 0
    total_db = 0

    for r in rows:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(200, 8, f"Order ID {r[0]}", ln=True)

        pdf.set_font("Helvetica", "", 12)
        pdf.cell(200, 8, f"Sandwich: {r[1]}", ln=True)
        pdf.cell(200, 8, f"Bhel: {r[2]}", ln=True)
        pdf.cell(200, 8, f"Sev Puri: {r[3]}", ln=True)
        pdf.cell(200, 8, f"Pani Puri: {r[4]}", ln=True)
        pdf.cell(200, 8, f"DB Puri: {r[5]}", ln=True)
        pdf.ln(4)

        total_sandwich += r[1]
        total_bhel += r[2]
        total_sev += r[3]
        total_pani += r[4]
        total_db += r[5]

    # ---- TOTAL SECTION ----
    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(200, 10, "Total Quantity Sold (All Orders)", ln=True)

    pdf.set_font("Helvetica", "", 12)
    pdf.cell(200, 8, f"Total Sandwich: {total_sandwich}", ln=True)
    pdf.cell(200, 8, f"Total Bhel: {total_bhel}", ln=True)
    pdf.cell(200, 8, f"Total Sev Puri: {total_sev}", ln=True)
    pdf.cell(200, 8, f"Total Pani Puri: {total_pani}", ln=True)
    pdf.cell(200, 8, f"Total DB Puri: {total_db}", ln=True)

    filename = "All_Orders_Report.pdf"
    pdf.output(filename)
    return filename

# -------------------- Previous Orders --------------------
st.subheader("Previous Orders")
cur.execute("SELECT * FROM sales ORDER BY id DESC")
rows = cur.fetchall()

for r in rows:
    st.write(f"Order ID {r[0]} — Sandwich:{r[1]}, Bhel:{r[2]}, Sev Puri:{r[3]}, Pani Puri:{r[4]}, DB Puri:{r[5]}")

# -------------------- Generate PDF for All Orders --------------------
if st.button("Generate PDF for All Orders"):
    if rows:
        pdf_file = generate_pdf_all_orders(rows)
        st.success(f"PDF generated for all orders!")
        st.markdown(get_pdf_download_link(pdf_file), unsafe_allow_html=True)
    else:
        st.warning("No orders found to generate PDF.")


