import cv2
from app.detector import ObjectDetector
from app.utils import FPSCounter, count_objects

def main():
    detector = ObjectDetector()
    fps_counter = FPSCounter()

    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = detector.detect(frame)
        annotated_frame = results[0].plot()

        # FPS
        fps = fps_counter.calculate_fps()
        cv2.putText(
            annotated_frame,
            f"FPS: {fps}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        # Object Count
        counts = count_objects(results)
        y_offset = 60
        for obj, count in counts.items():
            cv2.putText(
                annotated_frame,
                f"{obj}: {count}",
                (10, y_offset),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 0),
                2,
            )
            y_offset += 30

        cv2.imshow("Real-Time Object Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()