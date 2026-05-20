# Import thư viện
import streamlit as st
from PIL import Image
import cv2
import numpy as np
# Tiêu đề ứng dụng
st.title("Morphology Simulator")
# Upload ảnh
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"]
)
# Kiểm tra đã upload ảnh chưa
if uploaded_file is not None:
    # Đọc ảnh
    image = Image.open(uploaded_file)
    # Chuyển sang RGB để tránh lỗi màu
    image = image.convert("RGB")
    # Chuyển sang numpy array
    image_np = np.array(image)
    # Chuyển sang ảnh xám
    gray = cv2.cvtColor(
        image_np,
        cv2.COLOR_RGB2GRAY
    )
    # Slider threshold
    threshold_value = st.slider(
        "Threshold",
        0,
        255,
        127
    )
    # Chuyển sang ảnh nhị phân
    _, binary = cv2.threshold(
        gray,
        threshold_value,
        255,
        cv2.THRESH_BINARY
    )
    # Chọn kích thước kernel
    kernel_size = st.slider(
        "Kích thước Kernel",
        1,
        15,
        3,
        step=2
    )
    # Tạo kernel
    kernel = np.ones(
        (kernel_size, kernel_size),
        np.uint8
    )
    # Chọn phép toán morphology
    operation = st.selectbox(
        "Phép toán Morphology",
        [
            "Erosion",
            "Dilation",
            "Opening",
            "Closing"
        ]
    )
    # Xử lý morphology
    if operation == "Erosion":
        result = cv2.erode(
            binary,
            kernel,
            iterations=1
        )
    elif operation == "Dilation":
        result = cv2.dilate(
            binary,
            kernel,
            iterations=1
        )
    elif operation == "Opening":
        result = cv2.morphologyEx(
            binary,
            cv2.MORPH_OPEN,
            kernel
        )
    else:
        result = cv2.morphologyEx(
            binary,
            cv2.MORPH_CLOSE,
            kernel
        )
    # Tạo 4 cột hiển thị
    col1, col2, col3, col4 = st.columns(4)
    # Hiển thị ảnh gốc
    with col1:
        st.image(
            image_np,
            caption="Ảnh gốc",
            use_container_width=True
        )
    # Hiển thị ảnh xám
    with col2:
        st.image(
            gray,
            caption="Grayscale",
            use_container_width=True
        )
    # Hiển thị ảnh nhị phân
    with col3:
        st.image(
            binary,
            caption="Binary Image",
            use_container_width=True
        )
    # Hiển thị kết quả morphology
    with col4:
        st.image(
            result,
            caption="Morphology Result",
            use_container_width=True
        )
    # Hiển thị thông tin xử lý
    st.markdown("---")
    st.write("### Thông tin xử lý")
    st.write(f"Threshold: {threshold_value}")
    st.write(f"Kernel Size: {kernel_size} x {kernel_size}")
    st.write(f"Operation: {operation}")