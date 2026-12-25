from pathlib import Path

import cv2

from landmarks import FaceLandmarkDetector

MODEL_PATH = Path("models/shape_predictor_68_face_landmarks.dat")
SOURCE_DIR = Path("images")
OUTPUT_DIR = Path("output/task2")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    detector = FaceLandmarkDetector(model_path=MODEL_PATH)

    for path in sorted(SOURCE_DIR.glob(pattern="*.jpg")):
        image = cv2.imread(filename=str(path))
        shapes = detector.detect(image=image)
        cv2.imwrite(
            filename=str(OUTPUT_DIR / path.name),
            img=detector.draw(image=image, shapes=shapes),
        )
        print(f"{path.name}: faces found: {len(shapes)}")


if __name__ == "__main__":
    main()
