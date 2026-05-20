import streamlit as st
from PIL import Image
import cv2
import numpy as np
import time

# TITLE
st.title("📸 Morphology Simulator")

st.sidebar.header("⚙️ Điều khiển")

# MODE
mode = st.sidebar.radio(
    "Chọn chế độ",
    [
        "Upload ảnh",
        "Camera trực tiếp"
    ]
)

# THRESHOLD
threshold_value = st.sidebar.slider(
    "Threshold",
    0,
    255,
    127
)

# KERNEL
kernel_size = st.sidebar.slider(
    "Kernel Size",
    1,
    15,
    5,
    step=2
)

kernel = np.ones(
    (kernel_size, kernel_size),
    np.uint8
)

# MORPHOLOGY FUNCTION
def morphology_processing(binary, operation, kernel):

    if operation == "Phép co (Erosion)":

        return cv2.erode(
            binary,
            kernel,
            iterations=1
        )

    elif operation == "Phép giãn (Dilation)":

        return cv2.dilate(
            binary,
            kernel,
            iterations=1
        )

    elif operation == "Phép mở (Opening)":

        return cv2.morphologyEx(
            binary,
            cv2.MORPH_OPEN,
            kernel
        )

    else:

        return cv2.morphologyEx(
            binary,
            cv2.MORPH_CLOSE,
            kernel
        )

# UPLOAD MODE
if mode == "Upload ảnh":

    uploaded_file = st.file_uploader(
        "Upload ảnh",
        type=["png","jpg","jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        ).convert("RGB")

        image_np = np.array(image)
        image_np = cv2.resize(
            image_np,
            (400,300)
        )
        # grayscale
        gray = cv2.cvtColor(
            image_np,
            cv2.COLOR_RGB2GRAY
        )
        # threshold
        _, binary = cv2.threshold(
            gray,
            threshold_value,
            255,
            cv2.THRESH_BINARY_INV
        )
        # 4 morphology
        erosion = morphology_processing(
            binary,
            "Phép co (Erosion)",
            kernel
        )
        dilation = morphology_processing(
            binary,
            "Phép giãn (Dilation)",
            kernel
        )

        opening = morphology_processing(
            binary,
            "Phép mở (Opening)",
            kernel
        )

        closing = morphology_processing(
            binary,
            "Phép đóng (Closing)",
            kernel
        )
        # Row 1
        row1 = st.columns(3)

        with row1[0]:
            st.image(
                image_np,
                caption="Ảnh gốc",
                use_container_width=True
            )

        with row1[1]:
            st.image(
                gray,
                caption="Ảnh xám",
                use_container_width=True
            )

        with row1[2]:
            st.image(
                binary,
                caption="Ảnh nhị phân",
                use_container_width=True
            )

        # Row 2
        row2 = st.columns(4)

        with row2[0]:
            st.image(
                erosion,
                caption="Phép co (Erosion)",
                use_container_width=True
            )

        with row2[1]:
            st.image(
                dilation,
                caption="Phép giãn (Dilation)",
                use_container_width=True
            )

        with row2[2]:
            st.image(
                opening,
                caption="Phép mở (Opening)",
                use_container_width=True
            )

        with row2[3]:
            st.image(
                closing,
                caption="Phép đóng (Closing)",
                use_container_width=True
            )

# CAMERA MODE
else:

    run = st.checkbox(
        "Bật Camera"
    )

    FRAME_WINDOW = st.image([])

    camera = cv2.VideoCapture(0)

    threshold_rt = threshold_value
    kernel_rt = kernel_size

    while run:

        ret, frame = camera.read()

        if not ret:
            break

        frame = cv2.resize(
            frame,
            (300,250)
        )

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        _, binary = cv2.threshold(
            gray,
            threshold_rt,
            255,
            cv2.THRESH_BINARY_INV
        )

        kernel_live = np.ones(
            (kernel_rt, kernel_rt),
            np.uint8
        )

        # 4 morphology
        erosion = morphology_processing(
            binary,
            "Phép co (Erosion)",
            kernel_live
        )

        dilation = morphology_processing(
            binary,
            "Phép giãn (Dilation)",
            kernel_live
        )

        opening = morphology_processing(
            binary,
            "Phép mở (Opening)",
            kernel_live
        )

        closing = morphology_processing(
            binary,
            "Phép đóng (Closing)",
            kernel_live
        )

        # convert
        gray_bgr = cv2.cvtColor(
            gray,
            cv2.COLOR_GRAY2BGR
        )

        binary_bgr = cv2.cvtColor(
            binary,
            cv2.COLOR_GRAY2BGR
        )

        erosion_bgr = cv2.cvtColor(
            erosion,
            cv2.COLOR_GRAY2BGR
        )

        dilation_bgr = cv2.cvtColor(
            dilation,
            cv2.COLOR_GRAY2BGR
        )

        opening_bgr = cv2.cvtColor(
            opening,
            cv2.COLOR_GRAY2BGR
        )

        closing_bgr = cv2.cvtColor(
            closing,
            cv2.COLOR_GRAY2BGR
        )

        # labels
        cv2.putText(
            frame,
            "Original",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

        cv2.putText(
            gray_bgr,
            "Gray",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,255,255),
            2
        )

        cv2.putText(
            binary_bgr,
            "Binary",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,255,255),
            2
        )

        cv2.putText(
            erosion_bgr,
            "Erosion",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,255),
            2
        )

        cv2.putText(
            dilation_bgr,
            "Dilation",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,255),
            2
        )

        cv2.putText(
            opening_bgr,
            "Opening",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,255),
            2
        )

        cv2.putText(
            closing_bgr,
            "Closing",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,255),
            2
        )

        # info
        cv2.putText(
            frame,
            f"T:{threshold_rt}",
            (10,60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            f"K:{kernel_rt}",
            (10,85),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0,255,0),
            2
        )

        # stack 7 images
        top = np.hstack([
            frame,
            gray_bgr,
            binary_bgr
        ])

        bottom = np.hstack([
            erosion_bgr,
            dilation_bgr,
            opening_bgr,
            closing_bgr
        ])

        bottom = cv2.resize(
            bottom,
            (top.shape[1], bottom.shape[0])
        )

        final = np.vstack([
            top,
            bottom
        ])

        final = cv2.cvtColor(
            final,
            cv2.COLOR_BGR2RGB
        )

        FRAME_WINDOW.image(
            final
        )

        time.sleep(0.03)

    camera.release()

# INFO
st.markdown("---")

st.write(
    f"Threshold: {threshold_value}"
)

st.write(
    f"Kernel: {kernel_size}x{kernel_size}"
)