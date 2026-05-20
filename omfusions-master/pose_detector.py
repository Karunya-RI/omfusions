import requests
from config import API_URL

def get_pose_prediction(image_path):
    with open(image_path, "rb") as f:
        response = requests.post(API_URL, files={"file": f})
        try:
            return response.json().get("predictions", [])
        except Exception as e:
            print("⚠️ Error parsing response:", e, response.text)
            return []
if __name__ == "__main__":
    test_image = "frame.jpg"  # make sure you have a test image in the folder
    predictions = get_pose_prediction(test_image)
    print("🔍 Predictions:", predictions)
