import cv2
import numpy as np
import json
from skimage.metrics import structural_similarity as ssim
from PIL import Image

def align_images(img1, img2):
    # グレースケール変換
    g1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # 特徴点抽出&マッチング(ORB:速くて良い)
    orb = cv2.ORB_create(1000)
    kp1, des1 = orb.detectAndCompute(g1, None)
    kp2, des2 = orb.detectAndCompute(g2, None)
    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = matcher.match(des1, des2)
    if len(matches) < 4:
        print("Not enough matches!")
        return img2 # とりあえず無修正

    src_pts = np.float32([kp1[m.queryIdx].pt for m in matches])
    dst_pts = np.float32([kp2[m.trainIdx].pt for m in matches])

    # アフィン変換またはホモグラフィ
    H, mask = cv2.estimateAffinePartial2D(dst_pts, src_pts)
    aimg2 = cv2.warpAffine(img2, H, (img1.shape[1], img1.shape[0]))
    return aimg2

def detect_differences(img1, img2, min_area=80, mode="polygon"):
    # 差分マップ生成（SSIMもしくはabsdiffも可）
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    score, diff = ssim(gray1, gray2, full=True)
    diff = (diff * 255).astype("uint8")
    th = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)[1]
    # kernel = np.ones((7,7),np.uint8)
    # th = cv2.dilate(th, kernel, iterations=1)
    
    # 輪郭抽出
    contours, _ = cv2.findContours(th, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    mistake_list = []
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < min_area:
            continue
        points = cnt.squeeze().tolist()
        # 極端に小さい場合や点配列が少なすぎる場合は除外
        if mode == "polygon":
            if len(points) < 3: continue
            mistake = {"id": i+1, "type": "polygon", "points": points}
        else:
            (x, y), r = cv2.minEnclosingCircle(cnt)
            mistake = {"id": i+1, "type": "circle", "cx": int(x), "cy": int(y), "r": int(r)}
        mistake_list.append(mistake)
    return mistake_list

def main(image_a, image_b, outjson="out.json", debug_draw=False):
    img1 = cv2.imread(image_a)
    img2 = cv2.imread(image_b)

    # 位置合わせ
    aligned = align_images(img1, img2)

    # 差分領域抽出
    mistakes = detect_differences(img1, aligned)

    with Image.open(image_b) as img:
        width, height = img.size

    # JSON出力
    out = {
        "image": image_b,
        "height": height,
        "width": width,
        "mistakes": mistakes
    }
    with open(outjson, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    # デバッグ可視化
    if debug_draw:
        outimg = img2.copy()
        for m in mistakes:
            if m["type"] == "polygon":
                pts = np.array(m["points"], np.int32).reshape((-1, 1, 2))
                cv2.polylines(outimg, [pts], True, (0,0,255), 2)
            elif m["type"] == "circle":
                cv2.circle(outimg, (m["cx"],m["cy"]), m["r"], (0,0,255), 2)
        cv2.imwrite("diff_result.png", outimg)
        print("Debug image: diff_result.png")

if __name__ == "__main__":
    CORRECT_IMG = "correct_image.png"
    WRONG_IMG = "wrong_image.png"
    main(CORRECT_IMG, WRONG_IMG, debug_draw=True)