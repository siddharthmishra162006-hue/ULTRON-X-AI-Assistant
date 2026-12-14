import cv2

# Load OpenCV's pre-trained face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades
    + "haarcascade_frontalface_default.xml"
)


def detect_faces():
    """Detect faces in a live webcam feed."""

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return "I cannot access the webcam."

    print("ULTRON: Face detection activated!")
    print("Press Q to stop.")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("ULTRON: Could not capture the image.")
                break

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            # Draw a rectangle around each detected face
            for (x, y, w, h) in faces:
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

            cv2.putText(
                frame,
                f"Faces Detected: {len(faces)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            cv2.imshow(
                "ULTRON X - Face Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except Exception as error:
        print("Face Detection Error:", error)

    finally:
        camera.release()
        cv2.destroyAllWindows()

    return "Face detection stopped."



def count_faces():
    """Capture one image and count detected faces."""

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return "I cannot access the webcam."

    try:
        success, frame = camera.read()

        if not success:
            return "I could not capture an image."

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        count = len(faces)

        if count == 0:
            return "I cannot see any faces right now."

        if count == 1:
            return "I can see 1 face."

        return f"I can see {count} faces."

    except Exception as error:
        print("Face Counting Error:", error)
        return "Sorry, I could not count the faces."

    finally:
        camera.release()

if __name__ == "__main__":
    detect_faces()