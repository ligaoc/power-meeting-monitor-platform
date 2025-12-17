"""
视频流处理器
"""
from typing import Callable, Optional, AsyncGenerator
import asyncio
import cv2
import numpy as np
from datetime import datetime

from yolo.detector import YOLODetector, Detection
from yolo.behavior_analyzer import BehaviorAnalyzer, BehaviorType


class StreamProcessor:
    """视频流处理器"""
    
    def __init__(self, detector: Optional[YOLODetector] = None):
        self.detector = detector or YOLODetector()
        self.behavior_analyzer = BehaviorAnalyzer()
        self._running = False

    async def process_stream(
        self, 
        stream_url: str, 
        callback: Optional[Callable] = None,
        detect_behavior: bool = True
    ) -> AsyncGenerator[tuple, None]:
        """处理视频流"""
        cap = cv2.VideoCapture(stream_url)
        
        if not cap.isOpened():
            raise ConnectionError(f"Cannot open stream: {stream_url}")
        
        self._running = True
        frame_count = 0
        
        try:
            while self._running:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_count += 1
                
                # 每隔几帧进行检测以提高性能
                if frame_count % 3 == 0:
                    # 人体检测
                    persons = self.detector.detect_persons(frame)
                    
                    # 行为分析
                    behaviors = []
                    if detect_behavior and persons:
                        behaviors = self.behavior_analyzer.analyze(frame, persons)
                    
                    # 绘制检测结果
                    annotated_frame = self.detector.draw_detections(frame.copy(), persons)
                    
                    # 回调处理
                    if callback:
                        await callback(annotated_frame, persons, behaviors)
                    
                    yield (annotated_frame, persons, behaviors)
                
                await asyncio.sleep(0.01)  # 避免阻塞
        finally:
            cap.release()
            self._running = False

    def stop(self):
        """停止处理"""
        self._running = False

    async def capture_frame(self, stream_url: str) -> Optional[np.ndarray]:
        """捕获单帧"""
        cap = cv2.VideoCapture(stream_url)
        if not cap.isOpened():
            return None
        
        ret, frame = cap.read()
        cap.release()
        
        return frame if ret else None

    async def capture_violation(
        self, 
        frame: np.ndarray, 
        violation_type: str,
        bbox: tuple
    ) -> dict:
        """违规抓拍"""
        timestamp = datetime.utcnow().isoformat()
        
        # 在图像上标注违规区域
        x1, y1, x2, y2 = bbox
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
        cv2.putText(frame, violation_type, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # 编码为JPEG
        _, buffer = cv2.imencode('.jpg', frame)
        
        return {
            "timestamp": timestamp,
            "violation_type": violation_type,
            "image_data": buffer.tobytes(),
            "bbox": bbox
        }
