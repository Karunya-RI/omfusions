import time
import cv2
from config import SESSION_DURATION, ALARM_INTERVAL

def get_time_status(start_time, last_alarm):
    elapsed = int(time.time() - start_time)
    remaining = max(0, SESSION_DURATION - elapsed)
    alarm_triggered = time.time() - last_alarm >= ALARM_INTERVAL
    return elapsed, remaining, alarm_triggered

def draw_timer(frame, remaining):
    cv2.putText(frame, f"Time Left: {remaining}s", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 255), 2)
    return frame