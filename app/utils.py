import time

class FPSCounter:
    def __init__(self):
        self.prev_time = 0

    def calculate_fps(self):
        current_time = time.time()
        fps = 1 / (current_time - self.prev_time) if self.prev_time != 0 else 0
        self.prev_time = current_time
        return int(fps)


def count_objects(results):
    class_counts = {}
    names = results[0].names

    for box in results[0].boxes:
        class_id = int(box.cls[0])
        class_name = names[class_id]
        class_counts[class_name] = class_counts.get(class_name, 0) + 1

    return class_counts