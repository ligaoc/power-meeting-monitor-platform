"""
行为分析器
"""
from typing import List, Optional
from dataclasses import dataclass
from enum import Enum
import numpy as np

from app.config import settings
from yolo.detector import Detection


class BehaviorType(Enum):
    PHONE_USAGE = "phone_usage"
    SLEEPING = "sleeping"
    NORMAL = "normal"


@dataclass
class BehaviorResult:
    """行为分析结果"""
    person_bbox: tuple
    behavior: BehaviorType
    confidence: float


class BehaviorAnalyzer:
    """行为分析器"""
    
    def __init__(self):
        self.behavior_threshold = settings.YOLO_BEHAVIOR_THRESHOLD
        self.phone_model = None
        self._load_models()

    def _load_models(self):
        """加载行为识别模型"""
        # 这里可以加载专门的行为识别模型
        pass

    def analyze(self, frame: np.ndarray, person_detections: List[Detection]) -> List[BehaviorResult]:
        """分析行为"""
        results = []
        
        for person in person_detections:
            # 简化实现：基于姿态估计判断行为
            behavior = self._analyze_person(frame, person)
            results.append(behavior)
        
        return results

    def _analyze_person(self, frame: np.ndarray, person: Detection) -> BehaviorResult:
        """分析单个人的行为"""
        x1, y1, x2, y2 = person.bbox
        person_roi = frame[y1:y2, x1:x2]
        
        # 简化实现：返回正常行为
        # 实际应用中需要使用专门的行为识别模型
        return BehaviorResult(
            person_bbox=person.bbox,
            behavior=BehaviorType.NORMAL,
            confidence=0.9
        )

    def detect_phone_usage(self, frame: np.ndarray, person: Detection) -> Optional[BehaviorResult]:
        """检测玩手机行为"""
        # 实际实现需要检测手机物体并判断姿态
        return None

    def detect_sleeping(self, frame: np.ndarray, person: Detection) -> Optional[BehaviorResult]:
        """检测睡觉行为"""
        # 实际实现需要分析头部姿态
        return None
