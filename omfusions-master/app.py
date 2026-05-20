import cv2
from inference_sdk import InferenceHTTPClient

client = InferenceHTTPClient(
    api_url="https://detect.roboflow.com",
    api_key="#ROBOFLOW_API_KEY"
)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    cv2.imwrite("temp.jpg", frame)

    result = client.infer(
        "temp.jpg",
        model_id="suryanamaskar-steps-detection-a08nq-yvdlv/1"
    )

    predictions = result["predictions"]

    for pred in predictions:
        x = int(pred["x"])
        y = int(pred["y"])
        w = int(pred["width"])
        h = int(pred["height"])
        label = pred["class"]

        cv2.rectangle(
            frame,
            (x - w//2, y - h//2),
            (x + w//2, y + h//2),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            label,
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow("Surya Namaskar Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
