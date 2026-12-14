import cv2
import numpy as np
from insightface.app import FaceAnalysis

# ULTRON X - FACE RECOGNITION

MODEL_NAME = "buffalo_l"
SIMILARITY_THRESHOLD = 0.45

_face_app = None


def load_face_model():
    """Load the local face-analysis model."""
    global _face_app

    if _face_app is None:
        print("ULTRON: Loading face-recognition model...")

        _face_app = FaceAnalysis(
            name=MODEL_NAME,
            providers=["CPUExecutionProvider"]
        )

        _face_app.prepare(
            ctx_id=-1,
            det_size=(640, 640)
        )

    return _face_app


def capture_faces():
    """Capture one webcam image and analyze detected faces."""
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return None, "I cannot access the webcam."

    try:
        success, frame = camera.read()

        if not success:
            return None, "I could not capture an image."

        faces = load_face_model().get(frame)

        return faces, None

    except Exception as error:
        print("Face Recognition Error:", error)
        return None, "Sorry, I could not analyze the image."

    finally:
        camera.release()


def compare_faces(embedding1, embedding2):
    """Calculate cosine similarity between two face embeddings."""
    embedding1 = np.asarray(embedding1, dtype=np.float32)
    embedding2 = np.asarray(embedding2, dtype=np.float32)

    denominator = (
        np.linalg.norm(embedding1) *
        np.linalg.norm(embedding2)
    )

    if denominator == 0:
        return 0.0

    return float(np.dot(embedding1, embedding2) / denominator)

import json
from pathlib import Path

# Store face templates locally in the project folder.
FACE_DATA_FILE = Path(__file__).parent / "face_data.json"


def load_enrolled_faces():
    """Load previously enrolled face templates."""
    if not FACE_DATA_FILE.exists():
        return {}

    try:
        with open(FACE_DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return {}


def save_enrolled_faces(data):
    """Save face templates locally."""
    with open(FACE_DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def enroll_face(name, consent=False):
    """Enroll one consenting person using a captured face."""
    if not consent:
        return "Enrollment requires the person's consent."

    name = name.strip()

    if not name:
        return "Please provide a name."

    faces, error = capture_faces()

    if error:
        return error

    if not faces:
        return "I could not detect a face. Please try again."

    if len(faces) != 1:
        return "Please ensure exactly one face is visible."

    embedding = faces[0].embedding.tolist()

    enrolled = load_enrolled_faces()
    enrolled[name] = embedding
    save_enrolled_faces(enrolled)

    return f"{name} has been enrolled successfully."


def recognize_enrolled_face():
    """Compare a captured face against enrolled face templates."""
    faces, error = capture_faces()

    if error:
        return error

    if not faces:
        return "I could not detect a face."

    enrolled = load_enrolled_faces()

    if not enrolled:
        return "No faces have been enrolled yet."

    results = []

    for face in faces:
        best_name = None
        best_similarity = -1.0

        for name, saved_embedding in enrolled.items():
            similarity = compare_faces(
                face.embedding,
                saved_embedding
            )

            if similarity > best_similarity:
                best_similarity = similarity
                best_name = name

        if (
            best_name is not None
            and best_similarity >= SIMILARITY_THRESHOLD
        ):
            results.append(f"I recognize {best_name}.")
        else:
            results.append("I do not recognize this person.")

    return " ".join(results)


def delete_enrolled_face(name):
    """Delete an enrolled person's face template."""
    enrolled = load_enrolled_faces()

    if name not in enrolled:
        return f"No enrolled face was found for {name}."

    del enrolled[name]
    save_enrolled_faces(enrolled)

    return f"The enrolled face template for {name} has been deleted."



def recognize_face():
    """Detect faces and report whether they are enrolled."""
    faces, error = capture_faces()

    if error:
        return error

    if not faces:
        return "I could not detect any faces."

    return (
        f"I detected {len(faces)} face"
        f"{'s' if len(faces) != 1 else ''}. "
        "Face enrollment has not been configured yet."
    )


if __name__ == "__main__":
    print("\n==== ULTRON X FACE RECOGNITION ====")
    print("1. Detect faces")
    print("2. Enroll a person")
    print("3. Recognize enrolled faces")
    print("4. Delete an enrolled person")
    print("5. Exit")

    choice = input("Choose an option" ).strip()

    if choice == "1":
        print(recognize_face())

    elif choice == "2":
        name = input("Enter the person's name: ").strip()
        consent = input(
            "Has this person agreed to enrollment? (yes/no):"
        ).strip().lower()

        if consent == "yes":
            print(enroll_face(name,consent=True))
        else:
            print("Enrollment cancelled.")

    elif choice == "3":
        print(recognize_enrolled_face())

    elif choice == "4":
        name = input("Enter the name to delete: ").strip()
        confirmation = input(
            "Confirm deletion? (yes/no):"
        ).strip().lower()

        if confirmation == "yes":
            print(delete_enrolled_face(name))
        else:
            print("Deletion cancelled.")
                          
    elif choice == "5":
        print("Goodbye.")

    else:
        print("Invalid option.") 