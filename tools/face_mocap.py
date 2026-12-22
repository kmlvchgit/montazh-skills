"""Снимает мимику с видео по кадрам (MediaPipe Face Landmarker) для анимации персонажа.
Запуск: python3 tools/face_mocap.py ВИДЕО.mp4 выход.json [fps=30]
Нужно: pip install mediapipe; apt-get install -y libegl1 libgles2 (после apt-get update);
модель: curl -L -o face_landmarker.task https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
(хост storage.googleapis.com должен быть разрешён в сети окружения).
Выход: список кадров, в каждом — лица слева направо: jaw, funnel, pucker, smile, blinkL/R, brow, browDown, eyeX/eyeY, yaw/pitch/roll, cx, cy, w."""
import sys, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
src, out = sys.argv[1], sys.argv[2]; fps_out = float(sys.argv[3]) if len(sys.argv) > 3 else 30
opt = vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path='face_landmarker.task'), output_face_blendshapes=True,
    output_facial_transformation_matrixes=True, num_faces=3, running_mode=vision.RunningMode.IMAGE)
fl = vision.FaceLandmarker.create_from_options(opt)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); step = max(1, round(fps / fps_out)); i = 0; frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    if i % step == 0:
        r = fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB))); faces = []
        for k, bs in enumerate(r.face_blendshapes or []):
            b = {c.category_name: c.score for c in bs}; lm = np.array([[p.x, p.y] for p in r.face_landmarks[k]])
            m = np.array(r.facial_transformation_matrixes[k]); yaw = float(np.degrees(np.arctan2(-m[2, 0], np.hypot(m[2, 1], m[2, 2]))))
            pitch = float(np.degrees(np.arctan2(m[2, 1], m[2, 2]))); roll = float(np.degrees(np.arctan2(m[1, 0], m[0, 0])))
            faces.append(dict(jaw=b['jawOpen'], funnel=b['mouthFunnel'], pucker=b['mouthPucker'], smile=(b['mouthSmileLeft'] + b['mouthSmileRight']) / 2,
                blinkL=b['eyeBlinkLeft'], blinkR=b['eyeBlinkRight'], brow=b['browInnerUp'], browDown=(b['browDownLeft'] + b['browDownRight']) / 2,
                eyeX=(b['eyeLookOutLeft'] - b['eyeLookInLeft'] + b['eyeLookInRight'] - b['eyeLookOutRight']) / 2, eyeY=(b['eyeLookUpLeft'] + b['eyeLookUpRight'] - b['eyeLookDownLeft'] - b['eyeLookDownRight']) / 2,
                yaw=yaw, pitch=pitch, roll=roll, cx=float(lm[:, 0].mean()), cy=float(lm[:, 1].mean()), w=float(lm[:, 0].max() - lm[:, 0].min())))
        frames.append(sorted(faces, key=lambda d: d['cx']))
    i += 1
json.dump(frames, open(out, 'w'), ensure_ascii=False); print(len(frames), 'кадров мимики ->', out)
