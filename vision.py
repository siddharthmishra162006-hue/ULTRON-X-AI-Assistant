import cv2
from ultralytics import YOLO


# ==========================================
# ULTRON X - COMPUTER VISION MODULE
# ==========================================

MODEL_PATH = "yolov8n.pt"


def load_vision_model():
    """Load the YOLO object detection model."""
    return YOLO(MODEL_PATH)


# ==========================================
# FEATURE 1: REAL-TIME OBJECT DETECTION
# ==========================================

def start_object_detection():
    """Display live webcam video with detected objects."""

    print("ULTRON: Loading my vision model...")

    model = load_vision_model()
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("ULTRON: Unable to access the webcam.")
        return "Sorry, I cannot access the webcam,"

    print("ULTRON: Object detection activated!")
    print("Press Q to stop detection.")

    final_counts = {}

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("ULTRON: Unable to read camera frame.")
                break

            results = model.predict(
                source=frame,
                imgsz=416,
                conf=0.45,
                verbose=False
            )

            result = results[0]
            annotated_frame = results[0].plot()

            # Count detected objects in the current frame
            object_counts ={}

            for class_id in result.boxes.cls.tolist():
                object_name = model.names[int(class_id)]

                object_counts[object_name] = (
                    object_counts.get(object_name,0)+1
                )

            final_counts = object_counts.copy()

            # Display coounts on the video
            y_position = 30 

            cv2.putText(
                annotated_frame,
                "ULTRON X - LIVE VISION",
                (10, y_position),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0,255,0),
                2

            )

            y_position += 30

            for name, count in sorted(object_counts.items()):
                label = f"{name}: {count}"

                cv2.putText(
                    annotated_frame,
                    label,
                    (10, y_position),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0,255,0),
                    2

                )

                

            cv2.imshow(
                "ULTRON X - Real-Time Object Detection",
                annotated_frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except Exception as error:
        print("ULTRON Vision Error:", error)
        return "Sorry, an error occurred during object detection."

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("ULTRON: Object detection stopped.")

    if not final_counts:
        return "Camera closed. I could not identifyany objects."

    descriptions = [
        f"{count} {name}{'s' if count != 1 else ''}"
        for name, count in sorted(final_counts.items())
    ]

    return "Detction finished. I detected " + ",".join(descriptions) + "."


# ==========================================
# FEATURE 2: DESCRIBE VISIBLE OBJECTS
# ==========================================

def describe_visible_objects():
    """Detect objects and return their names and counts."""

    print("ULTRON: Checking what I can see...")

    model = load_vision_model()
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return "I cannot access the webcam."

    try:
        success, frame = camera.read()

        if not success:
            return "I could not capture an image from the webcam."

        results = model.predict(
            source=frame,
            imgsz=416,
            conf=0.45,
            verbose=False
        )

        object_counts = {}

        for class_id in results[0].boxes.cls.tolist():
            object_name = model.names[int(class_id)]

            object_counts[object_name] = (
                object_counts.get(object_name, 0) + 1
            )

        if not object_counts:
            return "I could not identify any objects clearly."

        descriptions = []

        for name, count in sorted(object_counts.items()):
            if count == 1:
                descriptions.append(f"1 {name}")
            else:
                descriptions.append(f"{count} {name}s")

        return "I can see " + ", ".join(descriptions) + "."

    except Exception as error:
        print("Vision Error:", error)
        return "Sorry, I could not analyze the camera image."

    finally:
        camera.release()


# ==========================================
# FEATURE 3: CHECK FOR A SPECIFIC OBJECT
# ==========================================

def ask_about_object(object_name):
    """Check whether a specific object is visible."""

    object_name = object_name.lower().strip()

    print(f"ULTRON: Checking for {object_name}...")

    model = load_vision_model()
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return "I cannot access the webcam."

    try:
        success, frame = camera.read()

        if not success:
            return "I could not capture an image."

        results = model.predict(
            source=frame,
            imgsz=416,
            conf=0.45,
            verbose=False
        )

        detected_objects = []

        for class_id in results[0].boxes.cls.tolist():
            name = model.names[int(class_id)].lower()
            detected_objects.append(name)

        count = detected_objects.count(object_name)

        if count == 1:
            return f"Yes, I can see a {object_name}."

        if count > 1:
            return f"Yes, I can see {count} {object_name}s."

        return f"I cannot see a {object_name} right now."

    except Exception as error:
        print("Vision Error:", error)
        return "Sorry, I could not analyze the camera image."

    finally:
        camera.release()


# ==========================================
# FEATURE 4: COUNT A SPECIFIC OBJECT
# ==========================================

def count_visible_objects(object_name):
    """Count how many instances of an object are visible."""

    object_name = object_name.lower().strip()

    print(f"ULTRON: Counting {object_name}...")

    model = load_vision_model()
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return "I cannot access the webcam."

    try:
        success, frame = camera.read()

        if not success:
            return "I could not capture an image from the webcam."

        results = model.predict(
            source=frame,
            imgsz=416,
            conf=0.45,
            verbose=False
        )

        count = 0

        for class_id in results[0].boxes.cls.tolist():
            detected_name = model.names[int(class_id)].lower()

            if detected_name == object_name:
                count += 1

        if count == 0:
            return f"I cannot see any {object_name}s right now."

        return f"I can see {count} {object_name}{'s' if count != 1 else ''}."

    except Exception as error:
        print("Vision Error:", error)
        return "Sorry, I could not count the objects."

    finally:
        camera.release()


# ==========================================
# RUN THIS FILE DIRECTLY
# ==========================================

if __name__ == "__main__":
    start_object_detection()