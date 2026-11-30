"""Снимает с видео по кадрам руки (MediaPipe Hand Landmarker) и позу тела (Pose Landmarker).
Запуск: python3 tools/body_mocap.py ВИДЕО.mp4 выход.json [fps=30]   (модели hand_landmarker.task и pose_landmarker.task рядом, см. tools/face_mocap.py про установку)
Выход: на кадр {"hands":[{side,wx,wy,ix,iy,tx,ty,curl:[большой,указ,средн,безым,мизинец],cx,cy}], "poses":[{shL,shR,elL,elR,wrL,wrR,nose}] (все x,y в 0..1)}"""
import sys, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
src, out = sys.argv[1], sys.argv[2]; fps_out = float(sys.argv[3]) if len(sys.argv) > 3 else 30
hl = vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path='hand_landmarker.task'), num_hands=2, running_mode=vision.RunningMode.IMAGE))
pl = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path='pose_landmarker.task'), num_poses=3, running_mode=vision.RunningMode.IMAGE))
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); step = max(1, round(fps / fps_out)); i = 0; frames = []
def d(a, b): return float(np.hypot(a.x - b.x, a.y - b.y))
while True:
    ok, f = cap.read()
    if not ok: break
    if i % step == 0:
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); fr = {'hands': [], 'poses': []}
        r = hl.detect(img)
        for k, lm in enumerate(r.hand_landmarks):
            w = lm[0]; palm = d(lm[0], lm[9]) + 1e-6
            curl = [max(0, min(1, 1 - d(lm[t], lm[0]) / (palm * (1.7 if t != 4 else 1.35)))) for t in (4, 8, 12, 16, 20)]
            fr['hands'].append(dict(side=r.handedness[k][0].category_name, wx=w.x, wy=w.y, ix=lm[8].x, iy=lm[8].y, tx=lm[4].x, ty=lm[4].y, mx=lm[9].x, my=lm[9].y, curl=curl, cx=float(np.mean([p.x for p in lm])), cy=float(np.mean([p.y for p in lm]))))
        p = pl.detect(img)
        for lm in p.pose_landmarks:
            g = lambda n: [lm[n].x, lm[n].y, lm[n].visibility]
            fr['poses'].append(dict(shL=g(11), shR=g(12), elL=g(13), elR=g(14), wrL=g(15), wrR=g(16), nose=g(0)))
        fr['poses'].sort(key=lambda q: q['nose'][0]); frames.append(fr)
    i += 1
json.dump(frames, open(out, 'w')); print(len(frames), 'кадров рук и тела ->', out)
