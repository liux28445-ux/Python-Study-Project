import cv2
import numpy as np
import os
import wget

# 使用YOLOv4-tiny模型，兼容性更好
MODEL_URLS = {
    'config': 'https://raw.githubusercontent.com/AlexeyAB/darknet/master/cfg/yolov4-tiny.cfg',
    'weights': 'https://github.com/AlexeyAB/darknet/releases/download/darknet_yolo_v4_pre/yolov4-tiny.weights',
    'classes': 'https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/coco.names'
}

# 模型文件保存路径
MODEL_PATHS = {
    'config': 'yolov4-tiny.cfg',
    'weights': 'yolov4-tiny.weights',
    'classes': 'coco.names'
}


def download_file(url, save_path):
    """下载文件并显示进度"""
    if os.path.exists(save_path):
        print(f"{os.path.basename(save_path)} 已存在，跳过下载")
        return

    print(f"正在下载 {os.path.basename(save_path)}...")
    try:
        wget.download(url, save_path)
        print("\n下载完成")
    except Exception as e:
        print(f"\n下载失败: {str(e)}")
        if os.path.exists(save_path):
            os.remove(save_path)
        raise


def ensure_model_files():
    """确保所有模型文件都存在，不存在则下载"""
    for key in MODEL_PATHS:
        path = MODEL_PATHS[key]
        if not os.path.exists(path):
            download_file(MODEL_URLS[key], path)
    print("所有模型文件准备就绪")


def load_model():
    """加载预训练的YOLOv4-tiny模型"""
    # 确保模型文件存在
    ensure_model_files()

    # 加载YOLOv4-tiny模型
    net = cv2.dnn.readNet(MODEL_PATHS['weights'], MODEL_PATHS['config'])

    # 设置计算后台和目标
    net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
    net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)

    # 获取所有层的名称
    layer_names = net.getLayerNames()

    # 获取输出层
    output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

    return net, output_layers


def load_classes():
    """加载类别名称"""
    with open(MODEL_PATHS['classes'], "r", encoding="utf-8") as f:
        classes = [line.strip() for line in f.readlines()]

    return classes


def detect_objects(frame, net, output_layers, classes, confidence_threshold=0.5, nms_threshold=0.4):
    """检测帧中的物体"""
    height, width, channels = frame.shape

    # 创建输入blob
    blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (416, 416), swapRB=True, crop=False)

    # 设置网络输入
    net.setInput(blob)

    # 前向传播获取输出
    outs = net.forward(output_layers)

    # 初始化检测结果列表
    class_ids = []
    confidences = []
    boxes = []

    # 解析输出结果
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]

            if confidence > confidence_threshold:
                # 物体中心坐标和宽高
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                # 计算边界框左上角坐标
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    # 非极大值抑制，消除重叠框
    indexes = cv2.dnn.NMSBoxes(boxes, confidences, confidence_threshold, nms_threshold)

    # 绘制检测结果
    colors = np.random.uniform(0, 255, size=(len(classes), 3))
    detected_objects = []

    for i in range(len(boxes)):
        if i in indexes.flatten():
            x, y, w, h = boxes[i]
            label = str(classes[class_ids[i]])
            confidence = confidences[i]
            color = colors[class_ids[i]]

            # 绘制边界框
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            # 绘制标签和置信度
            cv2.putText(frame, f"{label}: {confidence:.2f}", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            detected_objects.append({
                "class": label,
                "confidence": confidence,
                "box": (x, y, w, h)
            })

    return frame, detected_objects


def start_camera_detection(confidence_threshold=0.5):
    """启动摄像头进行实时物体检测"""
    # 加载模型和类别
    print("准备YOLOv4-tiny模型文件...")
    net, output_layers = load_model()
    classes = load_classes()

    # 打开摄像头 (0表示默认摄像头)
    print("启动摄像头...")
    cap = cv2.VideoCapture(0)

    # 检查摄像头是否成功打开
    if not cap.isOpened():
        print("无法打开摄像头，请检查摄像头是否正常工作")
        return

    print("开始实时识别，按 'q' 键退出...")

    try:
        while True:
            # 读取一帧图像
            ret, frame = cap.read()
            if not ret:
                print("无法获取图像帧")
                break

            # 检测物体
            result_frame, detected_objects = detect_objects(
                frame, net, output_layers, classes, confidence_threshold
            )

            # 显示帧率
            cv2.putText(result_frame, "Press 'q' to quit", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # 显示结果
            cv2.imshow('Real-time Object Detection', result_frame)

            # 按 'q' 键退出
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        # 释放资源
        cap.release()
        cv2.destroyAllWindows()
        print("程序已退出，摄像头已关闭")


def main():
    # 可配置的参数
    confidence_threshold = 0.5  # 置信度阈值，值越高识别越严格

    try:
        # 启动摄像头检测
        start_camera_detection(confidence_threshold)

    except Exception as e:
        print(f"发生错误: {str(e)}")
        print("如果问题持续存在，建议尝试:")
        print("1. 升级OpenCV: pip install --upgrade opencv-python")
        print("2. 安装特定版本: pip install opencv-python==4.5.5.64")


if __name__ == "__main__":
    main()
