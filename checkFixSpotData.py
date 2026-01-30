import cv2
import numpy as np
import json

def draw_grid(img, step_x=50, step_y=50, color=(120,120,120), thickness=1):
    h, w = img.shape[:2]
    # 縦線
    for x in range(0, w, step_x):
        cv2.line(img, (x, 0), (x, h), color, thickness)
        cv2.putText(img, str(x), (x+2, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)
    # 横線
    for y in range(0, h, step_y):
        cv2.line(img, (0, y), (w, y), color, thickness)
        cv2.putText(img, str(y), (5, y+18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)

def draw_mistake_annotation(image_path, json_path, output="out_checked.png", color=(0,0,255)):
    img = cv2.imread(image_path)
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    # グリッドと目盛りを追加
    draw_grid(img, step_x=50, step_y=50, color=(180,180,180), thickness=1)

    for m in data["mistakes"]:
        id_text = str(m["id"])
        if m["type"]=="polygon":
            pts = np.array(m["points"], np.int32)
            cv2.polylines(img, [pts.reshape((-1, 1, 2))], True, color, 2)
            center = tuple(np.mean(pts, axis=0).astype(int))
            cv2.putText(img, id_text, center, cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2)
        elif m["type"]=="circle":
            cv2.circle(img, (m["cx"], m["cy"]), m["r"], color, 2)
            cv2.putText(img, id_text, (m["cx"], m["cy"]-10), cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2)
    cv2.imwrite(output, img)
    print("チェック画像を出力しました:", output)

# 使い方
WRONG_IMG = "wrong_image.png"
OUTPUT_JSON = "FixedOutput.json"
draw_mistake_annotation(WRONG_IMG, OUTPUT_JSON)