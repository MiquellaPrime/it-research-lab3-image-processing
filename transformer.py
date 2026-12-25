import cv2
import numpy as np


class ImageTransformer:
    @staticmethod
    def rotate(image: np.ndarray, angle: float) -> np.ndarray:
        height, width = image.shape[:2]
        matrix = cv2.getRotationMatrix2D(
            center=((width - 1) / 2, (height - 1) / 2),
            angle=angle,
            scale=1.0,
        )
        return cv2.warpAffine(src=image, M=matrix, dsize=(width, height))

    @staticmethod
    def adjust_contrast(
        image: np.ndarray,
        alpha: float,
        beta: float,
    ) -> np.ndarray:
        result = np.rint(alpha * image + beta)
        return np.clip(a=result, a_min=0, a_max=255).astype(dtype=np.uint8)
