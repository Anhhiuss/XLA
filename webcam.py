import cv2
import numpy as np


# Mở webcam

camera = cv2.VideoCapture(0)


# Kiểm tra webcam

if not camera.isOpened():

    print("Không mở được camera")

    exit()


# Tạo kernel morphology

kernel = np.ones((15, 15), np.uint8)


# Giá trị threshold ban đầu

threshold_value = 127


# Vòng lặp webcam

while True:


    # Đọc frame

    ret, frame = camera.read()


    # Nếu lỗi frame

    if not ret:

        print("Không đọc được frame")

        break


    # Resize ảnh

    frame = cv2.resize(frame, (400, 300))


    # Chuyển sang ảnh xám

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )


    # Threshold ảnh

    _, binary = cv2.threshold(
        gray,
        threshold_value,
        255,
        cv2.THRESH_BINARY
    )


    # Morphology (Opening)

    morphology = cv2.morphologyEx(
        binary,
        cv2.MORPH_OPEN,
        kernel
    )


    # Chuyển ảnh xám sang BGR để ghép

    gray_bgr = cv2.cvtColor(
        gray,
        cv2.COLOR_GRAY2BGR
    )


    # Chuyển ảnh nhị phân sang BGR

    binary_bgr = cv2.cvtColor(
        binary,
        cv2.COLOR_GRAY2BGR
    )


    # Chuyển morphology sang BGR

    morphology_bgr = cv2.cvtColor(
        morphology,
        cv2.COLOR_GRAY2BGR
    )


    # Ghi tên ảnh


    cv2.putText(
        frame,
        "Anh goc",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )


    cv2.putText(
        gray_bgr,
        "Anh xam",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )


    cv2.putText(
        binary_bgr,
        "Anh nhi phan",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )


    cv2.putText(
        morphology_bgr,
        "Ket qua Morphology",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )


    # Hiển thị threshold hiện tại

    cv2.putText(
        morphology_bgr,
        f"Threshold: {threshold_value}",
        (10, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )


    # Vẽ viền trắng


    cv2.rectangle(
        frame,
        (0, 0),
        (399, 299),
        (255, 255, 255),
        2
    )


    cv2.rectangle(
        gray_bgr,
        (0, 0),
        (399, 299),
        (255, 255, 255),
        2
    )


    cv2.rectangle(
        binary_bgr,
        (0, 0),
        (399, 299),
        (255, 255, 255),
        2
    )


    cv2.rectangle(
        morphology_bgr,
        (0, 0),
        (399, 299),
        (255, 255, 255),
        2
    )


    # Ghép hàng trên

    top_row = np.hstack([
        frame,
        gray_bgr
    ])


    # Ghép hàng dưới

    bottom_row = np.hstack([
        binary_bgr,
        morphology_bgr
    ])


    # Ghép toàn màn hình

    final_screen = np.vstack([
        top_row,
        bottom_row
    ])


    # Hiển thị

    cv2.imshow(
        "Morphology Realtime",
        final_screen
    )


    # Đọc phím bấm

    key = cv2.waitKey(1) & 0xFF


    # Nhấn Q để thoát

    if key == ord('q'):

        break


    # Nhấn W để tăng threshold

    elif key == ord('w'):

        threshold_value += 5

        if threshold_value > 255:

            threshold_value = 255


    # Nhấn S để giảm threshold

    elif key == ord('s'):

        threshold_value -= 5

        if threshold_value < 0:

            threshold_value = 0


# Giải phóng webcam

camera.release()

cv2.destroyAllWindows()