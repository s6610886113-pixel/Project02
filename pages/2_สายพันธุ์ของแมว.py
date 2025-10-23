import streamlit as st

st.title("🐾 สายพันธุ์ของแมว")

st.write("แมวมีหลายสายพันธุ์ทั่วโลก ตัวอย่างสายพันธุ์ยอดนิยม:")

# แถวแรก
col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://www.purina.co.uk/sites/default/files/styles/square_medium_440x440/public/2022-06/British%20Shorthair.2.jpg?h=59e70545&itok=riJJtjDf", caption="British Shorthair")
    st.write("แมวขนสั้นอังกฤษ นิสัยสุภาพ เรียบร้อย และรักสงบ")

with col2:
    st.image("https://upload.wikimedia.org/wikipedia/commons/2/25/Siam_lilacpoint.jpg", caption="Siamese (แมวไทย)")
    st.write("แมววิเชียรมาศ ฉลาด ขี้เล่น และจงรักภักดี")

with col3:
    st.image("https://www.purina.co.uk/sites/default/files/styles/square_medium_440x440/public/2022-06/Persian%20Long%20Hair.2.jpg?h=00e3f93f&itok=kQYvwP0Z", caption="Persian")
    st.write("แมวเปอร์เซีย ขนฟู น่ารัก และชอบอยู่เงียบ ๆ")

st.divider()

# แถวที่สอง
col4, col5, col6 = st.columns(3)

with col4:
    st.image("https://mymodernmet.com/wp/wp-content/uploads/2020/10/maine-coon-cats-7.jpg", caption="Maine Coon")
    st.write("แมวตัวใหญ่ใจดีจากอเมริกา ขี้เล่นและเป็นมิตร")

with col5:
    st.image("https://petperfectbengals.com/wp-content/uploads/2024/05/DSC06926-scaled-e1720387607503.jpg", caption="Bengal")
    st.write("แมวลายเสือสุดเท่ พลังเยอะ ชอบปีนป่าย")

with col6:
    st.image("https://www.floppycats.com/wp-content/uploads/2023/07/ragdolls-go-limp.jpg", caption="Ragdoll")
    st.write("ตัวอ่อนและเชื่องมากเมื่อถูกอุ้ม เหมาะกับครอบครัว")

st.divider()

st.write("""
นอกจากนี้ยังมี **Scottish Fold**, **Russian Blue**, **Sphynx** และสายพันธุ์อื่น ๆ อีกมากมาย  
แต่สายพันธุ์เหล่านี้เป็นที่นิยมและพบเห็นได้บ่อยทั่วโลก 🐾
""")
