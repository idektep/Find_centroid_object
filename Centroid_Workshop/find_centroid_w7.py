import cv2
import numpy as np

# เปิดกล้อง
cap = cv2.VideoCapture(1)  # หรือใส่ index ของกล้องที่คุณใช้งาน

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # แปลงภาพจาก BGR เป็น HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # กำหนดช่วงของสีแดงใน HSV (อาจต้องปรับตาม lighting จริง)
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([179, 255, 255])

    # สร้าง mask สำหรับสีแดง
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = mask1 + mask2

    # หาคอนทัวร์ของวัตถุ
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    height, width, _ = frame.shape ### (480 X 640) #####
    cam_center = (int(width / 2), int(height / 2))

    ###############################################################################

    if contours:
        





    ################################################################################

       # แสดงกล้อง
    cv2.imshow("Camera", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()