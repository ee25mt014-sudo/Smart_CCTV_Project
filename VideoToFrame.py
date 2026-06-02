import cv2
import os

video_path = r"C:\Users\bhara\Downloads\vivo Office Kit\video_20260417_124435.mp4"
output_folder = r"D:\WEBTECH\computerVision\16_smartCCTV_project\16_smartCCTV_project\Data\Avinash"
os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

frame_count = 0
save_every = 10   # save every 10th frame

saved = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_count % save_every == 0:
        filename = os.path.join(output_folder, f"frame_{saved:04d}.jpg")
        cv2.imwrite(filename, frame)
        saved += 1

    frame_count += 1

cap.release()

print("Frames saved:", saved)