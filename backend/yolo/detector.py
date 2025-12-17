"""
YOLO检测器
"""
from typing import List, Optional, Tuple
import numpy as np
from dataclasses import dataclass

from app.config import settings


@dataclass
class Detection:
    """检测结果"""
    class_id: int
    class_name: str
    confidence: float
    bbox: Tuple[int, int, int, int]  # x1, y1, x2, y2


class YOLODetector:
    """YOLO检测器"""
    
    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path or settings.YOLO_MODEL_PATH
        self.model = None
        self.confidence_threshold = settings.YOLO_CONFIDENCE_THRESHOLD
        self._load_model()

    def _load_model(self):
        """加载YOLO模型"""
        try:
            from ultralytics import YOLO
            self.model = YOLO(self.model_path)
        except Exception as e:
            print(f"Warning: Failed to load YOLO model: {e}")
            self.model = None

    def detect(self, frame: np.ndarray) -> List[Detection]:
        """执行检测"""
        if self.model is None:
            return []
        
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        detections = []
        
        for result in results:
            boxes = result.boxes
            if boxes is None:
                continue
            
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                conf = float(box.conf[0])
                cls_id = int(box.cls[0])
                cls_name = self.model.names.get(cls_id, "unknown")
                
                detections.append(Detection(
                    class_id=cls_id,
                    class_name=cls_name,
                    confidence=conf,
                    bbox=(x1, y1, x2, y2)
                ))
        
        return detections

    def detect_persons(self, frame: np.ndarray) -> List[Detection]:
        """检测人体"""
        detections = self.detect(frame)
        return [d for d in detections if d.class_name == "person"]

    def draw_detections(self, frame: np.ndarray, detections: List[Detection]) -> np.ndarray:
        """在帧上绘制检测结果"""
        import cv2
        
        for det in detections:
            x1, y1, x2, y2 = det.bbox
            color = (0, 255, 0)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            label = f"{det.class_name}: {det.confidence:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        return frame
