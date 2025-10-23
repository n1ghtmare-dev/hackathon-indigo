from PySide6.QtGui import QImage, QPixmap
from ultralytics import YOLO
import cv2
import logging
import json


logging.basicConfig(
    level=logging.INFO
)

class ImageProcessor:
    def __init__(self, file_path, model_name):
        self.model = None
        self.select_model(model_name)
        self.file_path = file_path
        self.detection_data = None
        self.current_image = None

    def select_model(self, model_name):
        if model_name == "YOLO11l":
            self.load_yolo('models/yolo11l-obb.pt')
        elif model_name == "YOLO11l (DOTAv2)":
            self.load_yolo('models/yolo11l_dotav2.pt')
        elif model_name == "Indigo Custom":
            self.load_yolo('models/indigo_custom.pt')

    def extract_detection_data(self, result):
        if result.boxes is None:
            return {
                "objects_count": 0,
                "objects": [],
                "classes_count": 0,
                "confidence": 0.0
            }
        
        # Получаем bounding boxes
        boxes = result.boxes
        class_names = result.names
        
        objects = []
        class_counts = {}
        total_confidence = 0.0
        
        for i, box in enumerate(boxes):
            # Координаты bounding box
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            
            # Confidence
            conf = box.conf.item()
            
            # Class
            class_id = int(box.cls.item())
            class_name = class_names[class_id]
            
            # Объект
            obj_data = {
                "id": i,
                "class_id": class_id,
                "class_name": class_name,
                "confidence": conf,
                "bbox": {
                    "x1": int(x1), "y1": int(y1),
                    "x2": int(x2), "y2": int(y2),
                    "width": int(x2 - x1),
                    "height": int(y2 - y1)
                },
                "area": (x2 - x1) * (y2 - y1)
            }
            objects.append(obj_data)
            
            # Считаем классы
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
            total_confidence += conf
        
        # Общая статистика
        avg_confidence = total_confidence / len(objects) if objects else 0.0
        
        detection_data = {
            "objects_count": len(objects),
            "objects": objects,
            "classes_count": len(class_counts),
            "class_distribution": class_counts,
            "average_confidence": avg_confidence,
            "image_size": {
                "width": result.orig_shape[1],
                "height": result.orig_shape[0]
            }
        }
        
        return detection_data

    def save_data_to_json(self, filename=None):
        if not filename:
            filename = "data/boxes.json"
        boxes_data = []
    
        for obj in self.detection_data.get("objects", []):
            box_info = {
                "class": obj["class_name"],
                "confidence": round(obj["confidence"], 3),
                "bbox": obj["bbox"]
            }
            boxes_data.append(box_info)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(boxes_data, f, indent=2, ensure_ascii=False)
        
        logging.info(f"Save JSON data to {filename}")
        return filename

    def draw_polygons(self):
        # result_image = self.current_image.copy()
        result_image = cv2.imread(self.file_path)

        for obj in self.detection_data["objects"]:
            bbox = obj["bbox"]
            
            x1, y1, x2, y2 = bbox["x1"], bbox["y1"], bbox["x2"], bbox["y2"]
            
            cv2.rectangle(result_image, (x1, y1), (x2, y2), (255, 0, 0), 2)
            
            # # Подпись с классом
            # label = obj["class_name"]
            # cv2.putText(result_image, label, (x1, y1 - 10), 
            #         cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
    
        return result_image

    def load_image(self):
        self.current_image = cv2.imread(self.file_path)
        return self.current_image

    def load_yolo(self, path) -> None:
        try:
            self.model = YOLO(path)
        except Exception as e:
            logging.info(f"ERROR: {e}")

    def process_with_yolo(self, image):
        if self.model is None or image is None:
            return image
        try:
            results = self.model(image.copy(), device="mps")
            processed_image = results[0].plot()
            self.detection_data = self.extract_detection_data(results[0])
            print(self.detection_data)
            return processed_image
        except Exception as e:
            logging.info(f"Ошибка YOLO обработки: {e}")
            return image
        
    def cv_to_qt(self, image):
        if image is None:
            return None
        
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        
        qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
        return QPixmap.fromImage(qt_image)

