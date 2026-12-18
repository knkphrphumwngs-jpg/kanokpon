import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Football Field Booking",
    page_icon="⚽"
)

#กำหนดราคาตั๋ว
prices = {
    "สนามฟุตบอล 5 คน": 500,
    "สนามฟุตบอล 7 คน": 800,
    "สนามฟุตบอล 11 คน": 1500
}

#แสดงหัวข้อเว็บไซต์
st.title("⚽ Football Field Booking")
st.write("ระบบจองสนามฟุตบอลออนไลน์")

st.divider()

# แสดงรายการสนามฟุตบอล
st.subheader("🏟️ รายการสนามฟุตบอล")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("⚽ สนามฟุตบอล 5 คน")
  st.write("500 บาท / ชั่วโมง")

with col2:
  st.info("⚽ สนามฟุตบอล 7 คน")
  st.write("800 บาท / ชั่วโมง")

with col3:
  st.info("⚽ สนามฟุตบอล 11 คน")
  st.write("1,500 บาท / ชั่วโมง")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แ📝 จองสนามฟุตบอล")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
    "ลือกสนามฟุตบอล",
    ["สนามฟุตบอล 5 คน",
     "สนามฟุตบอล 7 คน",
     "สนามฟุตบอล 11 คน"]
)
quantity = st.number_input(
    "จำนวนชั่วโมงที่จอง",
    min_value=1,
    max_value=5,
    value=1
)

#คำนวณราคา
price = prices[field]
total = price * quantity

st.write("ราคาสนามต่อชั่วโมง:", price, "บาท")
st.write("จำนวนชั่วโมง:", quantity, "ชั่วโมง")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันการจอง
if st.button("ยืนยันการจองสนาม"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองสนามฟุตบอลเรียบร้อยแล้ว!")

    st.subheader("📋 สรุปรายการจอง")

     st.write("ชื่อผู้จอง:", name)
        st.write("เบอร์โทรศัพท์:", phone)
        st.write("สนาม:", field)
        st.write("วันที่จอง:", date)
        st.write("เวลาเริ่มต้น:", time)
        st.write("จำนวน:", quantity, "ชั่วโมง")
        st.write("ราคาต่อชั่วโมง:", price, "บาท")

    st.success(f"ยอดชำระทั้งหมด {total:,} บาท")
st.caption("Football Field Booking")
