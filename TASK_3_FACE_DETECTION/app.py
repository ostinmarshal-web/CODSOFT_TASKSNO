
from face_recognition import register_face, train_model, recognize_faces
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_image_path():
    path = input("Enter the image file path: ").strip().strip('"')

    if not os.path.isabs(path):
        path = os.path.join(BASE_DIR, path)

    return path


def main():
    while True:
        print("\n===================================")
        print(" FACE DETECTION AND RECOGNITION")
        print("===================================")
        print("1. Register a Face")
        print("2. Train Recognition Model")
        print("3. Recognize Faces in an Image")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter person's name: ").strip()

            if name and all(c.isalnum() or c in " _-" for c in name):
                image_path = get_image_path()
                register_face(name, image_path)
            else:
                print("Please enter a valid name.")

        elif choice == "2":
            train_model()

        elif choice == "3":
            image_path = get_image_path()
            recognize_faces(image_path)

        elif choice == "4":
            print("Application closed.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
