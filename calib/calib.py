import cv2
import numpy as np
import glob

# 设置棋盘格内角点数（例如 12x6）
chessboard_size = (9, 6)
square_size = 2.4  # 每个格子边长，单位 mm 或 cm（需与你打印时一致）

# 准备真实世界坐标（z=0平面）
objp = np.zeros((np.prod(chessboard_size), 3), np.float32)
objp[:, :2] = np.mgrid[0:chessboard_size[0],
                       0:chessboard_size[1]].T.reshape(-1, 2)
objp *= square_size

# 存储3D点和2D点
objpoints = []  # 3D点
imgpoints = []  # 2D点

# 读取棋盘格图像
images = glob.glob('./calib/*.png')
print(f"Found {len(images)} images for calibration.")

for fname in images:
    img = cv2.imread(fname)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 查找角点
    ret, corners = cv2.findChessboardCorners(gray, chessboard_size, None)
    if ret:
        objpoints.append(objp)
        imgpoints.append(corners)

        # 可视化角点
        cv2.drawChessboardCorners(img, chessboard_size, corners, ret)
        cv2.imshow('Corners', img)
        cv2.waitKey(100)

cv2.destroyAllWindows()

# 标定
ret, K, dist, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)

# 计算重投影误差
mean_error = 0
for i in range(len(objpoints)):
    imgpoints2, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], K, dist)
    error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2)/len(imgpoints2)
    mean_error += error

print("平均重投影误差：", mean_error / len(objpoints))

# 输出结果
print("相机内参矩阵 K =\n", K)
print("畸变系数 =\n", dist)
print("每张图的旋转向量 =\n", rvecs)
print("每张图的平移向量 =\n", tvecs)
