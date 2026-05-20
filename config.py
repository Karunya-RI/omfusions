from dotenv import load_dotenv
import os

load_dotenv()  # load variables from .env

API_KEY = os.getenv("ROBOFLOW_API_KEY")
MODEL_ID = "yoga-pose-detection-hxlen-kotdd/1"
API_URL = f"https://detect.roboflow.com/{MODEL_ID}?api_key={API_KEY}"

POSE_CLASSES = ["Balasana", "Tadasana", "Vrikshasana"]
SESSION_DURATION = 60  # seconds
ALARM_INTERVAL = 20    # seconds
FRAME_SIZE = (640, 640)