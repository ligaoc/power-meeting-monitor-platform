"""
监控服务
"""
from typing import Optional, AsyncGenerator
from supabase import Client

from app.core.exceptions import NotFoundError, StreamConnectionError


class MonitoringService:
    def __init__(self, db: Client):
        self.db = db
        self._active_detections = {}

    async def get_stream(self, camera_id: str) -> AsyncGenerator[bytes, None]:
        """获取视频流"""
        import cv2
        
        camera = self.db.table("cameras").select("*").eq("id", camera_id).single().execute()
        if not camera.data:
            raise NotFoundError("Camera", camera_id)
        
        stream_url = camera.data.get("stream_url", "")
        cap = cv2.VideoCapture(stream_url)
        
        if not cap.isOpened():
            raise StreamConnectionError(stream_url)
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                _, buffer = cv2.imencode('.jpg', frame)
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
        finally:
            cap.release()

    async def get_room_status(self, room_id: str) -> dict:
        """获取会议室实时状态"""
        room = self.db.table("meeting_rooms").select("*, cameras(*)").eq("id", room_id).single().execute()
        if not room.data:
            raise NotFoundError("Meeting room", room_id)
        
        cameras = room.data.get("cameras", [])
        online_count = sum(1 for c in cameras if c.get("status") == "online")
        
        return {
            "room_id": room_id,
            "room_name": room.data.get("name"),
            "cameras_total": len(cameras),
            "cameras_online": online_count,
            "detection_active": room_id in self._active_detections
        }

    async def start_detection(self, camera_id: str) -> bool:
        """启动AI检测"""
        self._active_detections[camera_id] = True
        return True

    async def stop_detection(self, camera_id: str) -> bool:
        """停止AI检测"""
        self._active_detections.pop(camera_id, None)
        return True

    async def get_detection_status(self) -> dict:
        """获取检测状态"""
        return {"active_cameras": list(self._active_detections.keys())}
