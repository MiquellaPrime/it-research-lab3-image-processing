from pathlib import Path

import cv2
import dlib
import numpy as np

UPSAMPLE_TIMES = 1
POINT_RADIUS = 2
POINT_COLOR = (0, 255, 0)


class FaceLandmarkDetector:
    def __init__(self, model_path: Path) -> None:
        self._detector = dlib.get_frontal_face_detector()
        self._predictor = dlib.shape_predictor(str(model_path))

    def detect(self, image: np.ndarray) -> list[dlib.full_object_detection]:
        rgb = cv2.cvtColor(src=image, code=cv2.COLOR_BGR2RGB)
        faces = self._detector(
            image=rgb,
            upsample_num_times=UPSAMPLE_TIMES,
        )
        return [self._predictor(image=rgb, box=face) for face in faces]

    @staticmethod
    def draw(
        image: np.ndarray,
        shapes: list[dlib.full_object_detection],
    ) -> np.ndarray:
        result = image.copy()
        for shape in shapes:
            for point in shape.parts():
                cv2.circle(
                    img=result,
                    center=(point.x, point.y),
                    radius=POINT_RADIUS,
                    color=POINT_COLOR,
                    thickness=cv2.FILLED,
                )
        return result
