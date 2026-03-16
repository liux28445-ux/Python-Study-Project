import dlib
import cv2

def load_detectors():
    """加载检测器（全部内置，无需额外文件）"""
    detectors = {
        # 1. dlib 内置 HOG+SVM 检测器（识别行人/人脸）
        "person/face": dlib.get_frontal_face_detector(),
        # 2. OpenCV 内置 Haar 级联检测器（识别眼睛、微笑）
        "eye": cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml"),
        "smile": cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")
    }
    return detectors

def detect_objects(image, detectors):
    """识别图像中的目标（人脸/行人、眼睛、微笑）"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    results = []

    # --------------------------
    # 1. dlib 检测人脸/行人
    # --------------------------
    faces = detectors["person/face"](gray, 1)  # 1=缩放系数，平衡精度和速度
    for face in faces:
        x1, y1 = face.left(), face.top()
        x2, y2 = face.right(), face.bottom()
        face_roi = gray[y1:y2, x1:x2]  # 人脸区域（用于后续检测眼睛/微笑）
        results.append(("person/face", x1, y1, x2, y2))

        # --------------------------
        # 2. OpenCV 检测人脸区域内的眼睛
        # --------------------------
        eyes = detectors["eye"].detectMultiScale(face_roi, scaleFactor=1.1, minNeighbors=5)
        for (ex, ey, ew, eh) in eyes:
            # 转换为原图坐标
            eye_x1 = x1 + ex
            eye_y1 = y1 + ey
            eye_x2 = eye_x1 + ew
            eye_y2 = eye_y1 + eh
            results.append(("eye", eye_x1, eye_y1, eye_x2, eye_y2))

        # --------------------------
        # 3. OpenCV 检测人脸区域内的微笑
        # --------------------------
        smiles = detectors["smile"].detectMultiScale(face_roi, scaleFactor=1.7, minNeighbors=22)
        for (sx, sy, sw, sh) in smiles:
            # 转换为原图坐标
            smile_x1 = x1 + sx
            smile_y1 = y1 + sy
            smile_x2 = smile_x1 + sw
            smile_y2 = smile_y1 + sh
            results.append(("smile", smile_x1, smile_y1, smile_x2, smile_y2))

    return results

def draw_results(image, results):
    """绘制识别结果（不同目标不同颜色+标签）"""
    # 颜色配置：人脸=绿色，眼睛=蓝色，微笑=红色
    colors = {
        "person/face": (0, 255, 0),
        "eye": (255, 0, 0),
        "smile": (0, 0, 255)
    }

    for label, x1, y1, x2, y2 in results:
        # 绘制边界框
        cv2.rectangle(image, (x1, y1), (x2, y2), colors[label], 2)
        # 绘制标签（避免超出画面）
        label_pos = (x1, y1-10) if y1 > 10 else (x1, y1+20)
        cv2.putText(image, label, label_pos,
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, colors[label], 2)
    return image

def detect_camera(detectors):
    """实时摄像头识别（默认模式，直接运行）"""
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # 降低分辨率提高速度
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        print("❌ 无法打开摄像头（检查是否被其他程序占用）")
        return

    print("📹 实时识别中... 按 'q' 键退出")
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # 镜像翻转画面（更自然）
        frame = cv2.flip(frame, 1)

        # 执行识别
        results = detect_objects(frame, detectors)
        # 绘制结果
        result_frame = draw_results(frame, results)

        # 显示画面
        cv2.imshow("实时识别（人脸/行人/眼睛/微笑）", result_frame)

        # 按 'q' 退出
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("✅ 识别结束")

def detect_image(detectors, img_path="test.jpg"):
    """识别图片（可选模式）"""
    image = cv2.imread(img_path)
    if image is None:
        print(f"❌ 无法读取图片：{img_path}（请检查路径是否正确）")
        return

    results = detect_objects(image, detectors)
    result_image = draw_results(image, results)

    cv2.imwrite("recognition_result.jpg", result_image)
    print(f"✅ 结果已保存为 recognition_result.jpg")
    cv2.imshow("图片识别结果", result_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # 加载检测器（全部内置，无需额外文件）
    print("🔧 加载检测器中...")
    detectors = load_detectors()
    print("✅ 检测器加载完成（可直接运行）")

    # 选择识别模式（默认摄像头实时识别，无需修改）
    # --------------------------
    # 模式1：实时摄像头识别（默认启用）
    detect_camera(detectors)
    # --------------------------
    # 模式2：识别图片（取消注释，替换为你的图片路径）
    # detect_image(detectors, img_path="你的图片.jpg")
    # --------------------------