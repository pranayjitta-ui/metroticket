import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64

#----------------------------
# OR GENERATION FUNCTION
#----------------------------
def generate_qr(data):
    qr = qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black",back_color="white")
    return img
#----------------------------
#
#----------------------------
st.set_page_config(page_title="metro ticket booking",page_icon="0")
st.title("metro ticket booking")
stations = ["ammerpet","miyapur","LB nagar","KBHP","JNTU"]
name= st.text_input("PASSENGER  NAME")
source = st.selectbox("source station",stations)
Destination =st.selectbox("Destination station",stations)
no_tickets = st.number_input("Number oT ickets",min_value=1, value=1)
price_per_ticket = 30
total_amount = no_tickets * price_per_ticket
st.info(f"Total Amount: {total_amount}")
#-------------------------
#
#-------------------------
if st.button("Book Ticket"):
    if name.strip() =="":
        st.error("please enter passenger name")

    elif source ==Destination:
        st.error("source and destination cannot be same")
    else:
        booking_id = str(uuid.uuid4())


        #---------------
        #
        #---------------
        qr_data = (
            f"BookingID: {booking_id}\n"
                  f"Name: {name}\n"f"From: {source}\n"f"TO: {Destination}\n" f"Tickets:{no_tickets}")

        qr_img  = generate_qr(qr_data)
        buf = BytesIO()
        qr_img.save(buf,format="PNG")
        qr_bytes =buf.getvalue()

        st.success("Ticket Booked Successfully")

        st.write("##Ticket Details")
        st.write(f"BookingID: {booking_id}")
        st.write(f"Passenger: {name}")
        st.write(f"From: {source}")
        st.write(f"TO: {Destination}")
        st.write(f"From: {source}")
        st.write(f"Tickets: {no_tickets}")
        st.write(f"Amount Paid: {total_amount}")
        st.image(qr_bytes, width=250)
        
