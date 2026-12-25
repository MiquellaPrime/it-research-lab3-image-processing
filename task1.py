from pathlib import Path

import cv2
import numpy as np

from transformer import ImageTransformer

SOURCE = Path("images/red_carpet_2014.jpg")
OUTPUT_DIR = Path("output/task1")
AUTHOR = "Popudniak"

ANGLES = (15, 45, -45)
CONTRASTS = (
    (0.5, 0),
    (1.5, 0),
    (2.0, 0),
    (1.0, -50),
    (1.0, 50),
    (1.5, -64),
)
FINAL_ALPHA, FINAL_BETA, FINAL_ANGLE = 1.5, -64, 15


def add_label(image: np.ndarray, text: str) -> np.ndarray:
    result = image.copy()
    # outline first, so the text is readable on any background
    for color, thickness in (((0, 0, 0), 6), ((255, 255, 255), 2)):
        cv2.putText(
            img=result,
            text=f"{text}, {AUTHOR}",
            org=(20, result.shape[0] - 30),
            fontFace=cv2.FONT_HERSHEY_SIMPLEX,
            fontScale=1.0,
            color=color,
            thickness=thickness,
            lineType=cv2.LINE_AA,
        )
    return result


def save(image: np.ndarray, name: str, text: str) -> None:
    cv2.imwrite(
        filename=str(OUTPUT_DIR / f"{name}.jpg"),
        img=add_label(image=image, text=text),
    )


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    image = cv2.imread(filename=str(SOURCE))
    save(image=image, name="original", text="original")

    # rotation
    for angle in ANGLES:
        save(
            image=ImageTransformer.rotate(image=image, angle=angle),
            name=f"rotate_{angle}",
            text=f"rotate {angle} deg",
        )

    # linear contrast
    for alpha, beta in CONTRASTS:
        save(
            image=ImageTransformer.adjust_contrast(
                image=image,
                alpha=alpha,
                beta=beta,
            ),
            name=f"contrast_a{alpha}_b{beta}",
            text=f"alpha={alpha} beta={beta}",
        )

    # both transformations
    contrasted = ImageTransformer.adjust_contrast(
        image=image,
        alpha=FINAL_ALPHA,
        beta=FINAL_BETA,
    )
    save(
        image=ImageTransformer.rotate(image=contrasted, angle=FINAL_ANGLE),
        name="final",
        text=f"alpha={FINAL_ALPHA} beta={FINAL_BETA} rotate {FINAL_ANGLE} deg",
    )


if __name__ == "__main__":
    main()
