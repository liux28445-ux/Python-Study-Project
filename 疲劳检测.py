import numpy as np
import dlib
import cv2
from sklearn.metrics.pairwise import euclidean_distances  # 计算欧氏距离
from PIL import Image, ImageDraw, ImageFont  # pip install pillow


def eye_aspect_ratio(eye):
    """-------------计算眼睛纵横比-------------
    #    1   2
    # 0         3   <----这是眼睛的6个关键点
    #    5   4
    """
    A = euclidean_distances(eye[1].reshape(1, 2), eye[5].reshape(1, 2))
    B = euclidean_distances(eye[2].reshape(1, 2), eye[4].reshape(1, 2))
    C = euclidean_distances(eye[0].reshape(1, 2), eye[3].reshape(1, 2))
    ear = ((A + B) / 2.0) / C  # 纵横比
    return ear


def cv2AddChineseText(img, text, position, textColor=(0, 255, 0), textSize=30):
    """向图片中添加中文"""
    if isinstance(img, np.ndarray):  # 判断是否OpenCV图片类型
        img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))  # 步骤array转image的转换
    draw = ImageDraw.Draw(img)  # 在图片上创建一个绘图的对象
    # 字体的格式
    fontStyle = ImageFont.truetype("simsun.ttc", textSize, encoding="utf-8")
    draw.text(position, text, textColor, font=fontStyle)  # 绘制文本
    return cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2BGR)  # 转换回OpenCV格式


def drawEye(eye):  # 绘制眼眶凸包
    eyeHull = cv2.convexHull(eye)
    cv2.drawContours(frame, [eyeHull], -1, (0, 255, 0), 1)


COUNTER = 0  # 闭眼持续次数统计
detector = dlib.get_frontal_face_detector()  # 构造脸部位置检测器
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")  # 读取人脸关键点定位模型
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    faces = detector(frame, 0)  # 获取人脸
    for face in faces:  # 循环遍历每一个人脸
        shape = predictor(frame, face)  # 获取关键点
        # 将关键点转换为坐标(x,y)的形式
        shape = np.array([[p.x, p.y] for p in shape.parts()])
        rightEye = shape[36:42]  # 右眼，关键点索引从36到41（不包含42）
        leftEye = shape[42:48]  # 左眼，关键点索引从42到47（不包含48）
        rightEAR = eye_aspect_ratio(rightEye)  # 计算右眼纵横比
        leftEAR = eye_aspect_ratio(leftEye)  # 计算左眼纵横比
        ear = (leftEAR + rightEAR) / 2.0  # 均值处理

        if ear < 0.3:  # 小于0.3认为闭眼，也可能是眨眼
            COUNTER += 1  # 每检测到一次，将+1
            if COUNTER >= 50:  # 持续50帧都闭眼，则警报
                frame = cv2AddChineseText(frame, "!!!!!报警!!!!! ", (250, 250))
        # 宽高比>0.3，则计数器清零、解除疲劳标志
        else:
            COUNTER = 0  # 闭眼次数清零
        drawEye(leftEye)  # 绘制左侧凸包
        drawEye(rightEye)  # 绘制右侧凸包
        info = "EAR: {:.2f}".format(ear[0][0])
        frame = cv2AddChineseText(frame, info, (0, 30))  # 显示眼睛闭合程度值
    cv2.imshow("Frame", frame)
    # 捕获按键
    key = cv2.waitKey(1)
    # 如果按下Ecs键，则退出（Esc的ASCII码为27）
    if key == 27:
        break
cv2.destroyAllWindows()
cap.release()