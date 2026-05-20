import cv2

def update_score(current_score, confidence):
    return current_score + 1 if confidence > 0.4 else current_score  # ✅ Lowered threshold

def draw_score(frame, score):
    cv2.putText(frame, f"Score: {score}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
