
import cv2
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
TRAINER_DIR = os.path.join(BASE_DIR, "trainer")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(DATASET_DIR, exist_ok=True)
os.makedirs(TRAINER_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def detect_faces(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Image not found. Check the file path.")
        return None, None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = FACE_CASCADE.detectMultiScale(
        gray, scaleFactor=1.2, minNeighbors=5, minSize=(30, 30)
    )

    return image, faces


def register_face(name, image_path):
    image, faces = detect_faces(image_path)

    if image is None:
        return

    if len(faces) == 0:
        print("No faces detected in the image.")
        return

    person_dir = os.path.join(DATASET_DIR, name)
    os.makedirs(person_dir, exist_ok=True)

    count = 0

    for (x, y, w, h) in faces:
        face = cv2.cvtColor(image[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
        face = cv2.resize(face, (200, 200))

        count += 1
        cv2.imwrite(
            os.path.join(person_dir, f"{count}.jpg"), face
        )

    print(f"Successfully registered {count} face(s) for {name}.")


def train_model():
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    labels = []
    label_names = {}

    label_id = 0

    for person_name in sorted(os.listdir(DATASET_DIR)):
        person_path = os.path.join(DATASET_DIR, person_name)

        if not os.path.isdir(person_path):
            continue

        label_names[label_id] = person_name

        for filename in os.listdir(person_path):
            image_path = os.path.join(person_path, filename)
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

            if image is not None:
                image = cv2.resize(image, (200, 200))
                faces.append(image)
                labels.append(label_id)

        label_id += 1

    if not faces:
        print("No registered faces. Register someone first.")
        return

    recognizer.train(faces, np.array(labels))

    recognizer.save(os.path.join(TRAINER_DIR, "face_model.yml"))
    np.save(os.path.join(TRAINER_DIR, "names.npy"), label_names)

    print("Model trained successfully!")


def recognize_faces(image_path):
    model_path = os.path.join(TRAINER_DIR, "face_model.yml")
    names_path = os.path.join(TRAINER_DIR, "names.npy")

    if not os.path.exists(model_path):
        print("Please train the model first.")
        return

    image, faces = detect_faces(image_path)

    if image is None:
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(model_path)

    names = np.load(names_path, allow_pickle=True).item()

    if len(faces) == 0:
        print("No faces detected.")
        return

    for (x, y, w, h) in faces:
        face = cv2.cvtColor(image[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
        face = cv2.resize(face, (200, 200))

        label, confidence = recognizer.predict(face)

        if confidence < 70 and label in names:
            name = names[label]
            color = (0, 255, 0)
        else:
            name = "Unknown"
            color = (0, 0, 255)

        cv2.rectangle(image, (x, y), (x+w, y+h), color, 2)
        cv2.putText(
            image, name, (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2
        )

    output_path = os.path.join(OUTPUT_DIR, "recognized_faces.jpg")
    cv2.imwrite(output_path, image)

    print(f"Recognition completed. Detected {len(faces)} face(s).")
    print(f"Result saved at: {output_path}")
