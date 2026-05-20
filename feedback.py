import cv2

def draw_feedback(frame, pose_name, confidence):
    text = f"{pose_name} ({confidence:.2f})"
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

def draw_keypoints(frame, keypoints):
    for kp in keypoints:
        if kp is None:
            continue
        x, y = int(kp["x"]), int(kp["y"])
        name = kp.get("class", "kp")
        conf = kp.get("confidence", 0)
        if conf > 0.3:
            cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
            cv2.putText(frame, name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
