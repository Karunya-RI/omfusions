import cv2
import time
from pose_detector import get_pose_prediction
from feedback import draw_feedback, draw_keypoints
from gamification import update_score, draw_score
from timer import get_time_status, draw_timer

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not accessible")
    exit()

start_time = time.time()
last_alarm = start_time
score = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 640))

    # Save frame only if your model REQUIRES image path
    cv2.imwrite("frame.jpg", frame)
    predictions = get_pose_prediction("frame.jpg")

    if predictions and isinstance(predictions, list) and predictions[0] and "keypoints" in predictions[0]:
        pose_name = predictions[0].get("class", "Unknown")
        confidence = predictions[0].get("confidence", 0)

        score = update_score(score, confidence)
        draw_feedback(frame, pose_name, confidence)
        draw_keypoints(frame, predictions[0]["keypoints"])
    else:
        cv2.putText(frame, "⚠️ No keypoints detected",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 0, 255), 2)

    elapsed, remaining, alarm_triggered = get_time_status(start_time, last_alarm)

    draw_score(frame, score)
    draw_timer(frame, remaining)

    if alarm_triggered:
        print("🔔 Alarm: Time to switch pose or check alignment!")
        last_alarm = time.time()

    # Red alignment box + instruction
    cv2.rectangle(frame, (0, 0), (639, 639), (0, 0, 255), 2)
    cv2.putText(frame, "Align full body inside red box",
                (10, 630), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 2)

    cv2.imshow("Yoga Pose Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q') or remaining == 0:
        break

cap.release()
cv2.destroyAllWindows()
print(f"✅ Session complete! Final score: {score}")

