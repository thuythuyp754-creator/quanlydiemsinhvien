


import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ và tên": [ 
    "Phạm Anh Thư",
    "Trần Phan Thiên Kim",
    "Phạm Đình Vũ",
    "Phạm Phú Thịnh",
    "Võ Hà Nghĩa Dũng",
    "Đỗ Ngọc Phượng",
    "Nguyễn Hà Anh",
    "Đỗ Thị Như Phượng",
    "Hà Thị Loan",
    "Phạm Văn Hoài"
],

    "MSSV": [2072008, 31072008, 16112008, 6032023, 2012008, 1132008, 31072008, 10042008, 7031983, 8031976
        
    ],
    "Chuyên cần": [8,7,9,10,7.8,9.3,6.9,10,8.5,7.5
        
    ],
    "Giữa kỳ": [9,8,9.2,7,8.5,10,6.8,8,5.8,10
        
    ],
    "Cuối kỳ": [7.8,8,9,10,9.6,8,5.8,10,8.5,9
        
    ],
}

df = pd.DataFrame(data)
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

df["Tổng kết"] = df["Tổng kết"].round(2)

st.subheader("BẢNG ĐIỂM SINH VIÊN")
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tổng kết"].apply(xep_loai)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("BẢNG ĐIỂM SINH VIÊN")
st.dataframe(df, use_container_width=True)

st.subheader("THỐNG KÊ KẾT QUẢ HỌC TẬP")

diem_trung_binh = df["Tổng kết"].mean()

sinh_vien_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tổng kết"].idxmin()]

so_sinh_vien_dat = (df["Tổng kết"] >= 5).sum()

col1, col2 = st.columns(2)

col1.metric("Điểm trung bình lớp", round(diem_trung_binh, 2))
col2.metric("Số sinh viên đạt", so_sinh_vien_dat)

st.write("Sinh viên có điểm cao nhất:")
st.write(sinh_vien_cao_nhat)

st.write("Sinh viên có điểm thấp nhất:")
st.write(sinh_vien_thap_nhat)

st.subheader("TRA CỨU THÔNG TIN SINH VIÊN")

ten_sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"].tolist()
)

sinh_vien = df[df["Họ và tên"] == ten_sinh_vien].iloc[0]

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sinh_vien["Chuyên cần"])
col2.metric("Giữa kỳ", sinh_vien["Giữa kỳ"])
col3.metric("Cuối kỳ", sinh_vien["Cuối kỳ"])

col4, col5 = st.columns(2)

col4.metric("Tổng kết", sinh_vien["Tổng kết"])
col5.metric("Xếp loại", sinh_vien["Xep_loai"])

st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Họ và tên"], df["Tổng kết"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên")

ax.invert_yaxis()

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

st.caption("Người thực hiện: Phạm Thuy Thuy")
st.caption("MSSV: 051308000093")
