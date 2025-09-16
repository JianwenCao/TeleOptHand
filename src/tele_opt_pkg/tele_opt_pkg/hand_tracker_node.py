import rclpy
from rclpy.node import Node
import cv2
import mediapipe as mp
import numpy as np
import time
from interfaces.msg import HandData, Hands
from transformers import pipeline
from PIL import Image
from accelerate.test_utils.testing import get_backend
from scipy.spatial import ConvexHull, Delaunay

class HandTrackerNode(Node):
    def __init__(self):
        super().__init__('hand_tracker')
        self.get_logger().info('Node "hand_tracker" has been started.')
        self.timer = self.create_timer(0.05, self.timer_callback)
        self._publisher = self.create_publisher(Hands, 'hand_tracker_node_publish', 10)

        self.vis = True
        self.flip = False
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
        self.mp_drawing = mp.solutions.drawing_utils

        # automatically detects the underlying device type (CUDA, CPU, XPU, MPS, etc.)
        device, _, _ = get_backend()
        self.pipe = pipeline("depth-estimation", model="/home/jianwen/.cache/huggingface/hub/models--depth-anything--Depth-Anything-V2-Small-hf/snapshots/5426e4f0f36572d16453bbda7a8389317b1bef99", device=device, use_fast=True)

        self.cap = cv2.VideoCapture(0)
        assert self.cap.isOpened(), "Failed to open camera"
        self.fps_counter, self.fps_display = 0, 0
        self.fps_start_time = time.time()

        self.fx, self.fy, self.cx, self.cy = 715, 715, 310, 240
        self.K = np.array([[self.fx, 0, self.cx], [0, self.fy, self.cy], [0, 0, 1]])
        self.dist = None
        self.sensor_intrinsics = [np.array([self.fx, 0, self.cx]), np.array([0, self.fy, self.cy]), np.array([0, 0, 1])]

        # Robot hand joint limits
        self.joint_limits = {
                'index': (0, 84.),
                'middle': (0, 84.),
                'pinky': (0, 84.),
                'ring': (0, 84.),
                'thumb_yaw': (0, 74.),
                'thumb_pitch': (0, 34.),
        }

        # Finger joint indices in MediaPipe for bending
        self.finger_definitions = {
            'index'         : [5, 6],
            'middle'        : [9, 10],
            'pinky'         : [17, 18],
            'ring'          : [13, 14],
            'thumb_yaw'     : [2, 3],
            'thumb_pitch'   : [2, 3],
        }

    def timer_callback(self):
        hands = Hands()

        self.fps_counter += 1
        current_time = time.time()
        if current_time - self.fps_start_time >= 1.0:  # Update FPS every second
            self.fps_display = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = current_time
        
        flag, frame = self.cap.read()
        assert flag, "Failed to read frame from camera"
        frame = cv2.undistort(frame, self.K, self.dist) if self.dist is not None else frame
        frame = cv2.flip(frame, 1) if self.flip else frame
        viz_img = frame.copy()
        h, w, _ = frame.shape
        
        # Get depth estimation for the entire frame
        pred = self.pipe(Image.fromarray(frame))
        depth = 1 / (np.array(pred["predicted_depth"]) + 1e-6)
        depth_image = np.array(pred["depth"]) 
        
        results = self.hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if results.multi_hand_landmarks:
            for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                hand_label = handedness.classification[0].label
                if hand_label == "Left":
                    if not self.flip:
                        hand_label = "Right"
                elif hand_label == "Right":
                    if not self.flip:
                        hand_label = "Left"
                
                kpts_2d = []
                for i, landmark in enumerate(hand_landmarks.landmark):
                    x, y = int(landmark.x * w), int(landmark.y * h)
                    x = np.clip(x, 0, w - 1); y = np.clip(y, 0, h - 1)
                    kpts_2d.append(np.array([x, y]))

                R, T, viz_img, all_3d_kpts_obj = self.solve_pnp(kpts_2d, depth, frame, viz_img, hand_label)
                angles = self.calculate_finger_angles(all_3d_kpts_obj)
                
                hand = HandData()
                hand.index = angles['index']
                hand.middle = angles['middle']
                hand.pinky = angles['pinky']
                hand.ring = angles['ring']
                hand.thumb_yaw = angles['thumb_yaw']
                hand.thumb_pitch = angles['thumb_pitch']
                hand.hand_label = hand_label
                hand.h = [ R[0, 0].item(), R[0, 1].item(), R[0, 2].item(),
                           R[1, 0].item(), R[1, 1].item(), R[1, 2].item(),
                           R[2, 0].item(), R[2, 1].item(), R[2, 2].item(),
                           T[0, 0].item(), T[1, 0].item(), T[2, 0].item()]
                
                hands.hands.append(hand)
        self._publisher.publish(hands)
        if len(hands.hands) > 0:
            # format the output into 2 precision for printing only
            formatted_hands = []
            for hand in hands.hands:
                formatted_hand = {
                    "hand": hand.hand_label,
                    "index": f"{hand.index:.2f}",
                    "middle": f"{hand.middle:.2f}",
                    "pinky": f"{hand.pinky:.2f}",
                    "ring": f"{hand.ring:.2f}",
                    "thumb_yaw": f"{hand.thumb_yaw:.2f}",
                    "thumb_pitch": f"{hand.thumb_pitch:.2f}",
                }
                formatted_hands.append(formatted_hand)
            self.get_logger().info(f"{formatted_hands}")

        if self.vis:
            # Convert depth image to displayable format
            depth_colored = cv2.applyColorMap(depth_image.astype(np.uint8), cv2.COLORMAP_JET)
            
            # Resize depth image to match frame width
            depth_resized = cv2.resize(depth_colored, (w, h))
            
            if results.multi_hand_landmarks:
                for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                    hand_label = handedness.classification[0].label
                    if hand_label == "Left":
                        if not self.flip:
                            hand_label = "Right"
                    elif hand_label == "Right":
                        if not self.flip:
                            hand_label = "Left"
                    wrist = hand_landmarks.landmark[0]
                    
                    # Draw landmarks on RGB frame
                    self.mp_drawing.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    for idx, landmark in enumerate(hand_landmarks.landmark):
                        cx, cy = int(landmark.x * w), int(landmark.y * h)
                        cv2.putText(frame, str(idx), (cx, cy), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
                    
                    # Draw landmarks on depth image
                    self.mp_drawing.draw_landmarks(depth_resized, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    for idx, landmark in enumerate(hand_landmarks.landmark):
                        cx, cy = int(landmark.x * w), int(landmark.y * h)
                        # Use white color for better visibility on depth image
                        cv2.circle(depth_resized, (cx, cy), 3, (255, 255, 255), -1)
                        cv2.putText(depth_resized, str(idx), (cx, cy), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                    
                    # Add hand labels
                    label_x, label_y = int(wrist.x * w), int(wrist.y * h - 20)
                    cv2.putText(frame, hand_label, (label_x, label_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                    cv2.putText(depth_resized, hand_label, (label_x, label_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
                    
            cv2.putText(frame, f"FPS: {self.fps_display}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
            cv2.putText(depth_resized, "Depth Estimation", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            combined_frame = np.vstack((frame, depth_resized))

            info_frame = np.zeros_like(viz_img)
            h_info, w_info, _ = info_frame.shape

            def draw_pose_vectors(frame, R, T, hand_label, frame_dims):
                """
                在信息帧上绘制手的坐标轴 (来自R) 和位移向量 (T)。
                """
                h, w = frame_dims
                # --- 可视化设置 ---
                scale = 50  # 绘制坐标轴的长度
                
                # 设置坐标轴可视化小工具的原点
                if hand_label == "Left":
                    origin_x, origin_y = int(w * 0.25), h - 160
                    text_pos_x = 10
                else: # Right hand
                    origin_x, origin_y = int(w * 0.75), h - 160
                    text_pos_x = w - 250

                origin_point_2d = (origin_x, origin_y)

                # --- 绘制代表 R 的坐标轴 ---
                # R 的列是手部坐标系的基向量 (x,y,z) 在相机坐标系下的表示
                # 我们使用常用的计算机图形学颜色: X=红色, Y=绿色, Z=蓝色
                colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0)] # OpenCV BGR 格式的 红, 绿, 蓝
                axis_labels = ["X", "Y", "Z"]

                for i in range(3):
                    # 从旋转矩阵中获取轴向量
                    axis_vector = R[:, i]
                    
                    # 将3D向量投影到2D平面进行绘制。我们使用 x 和 y 分量。
                    # 图像坐标系中的y轴是向下的，所以我们对向量的y分量取反。
                    end_point_2d = (int(origin_point_2d[0] + scale * axis_vector[0]),
                                    int(origin_point_2d[1] - scale * axis_vector[1]))

                    # 绘制轴线
                    cv2.line(frame, origin_point_2d, end_point_2d, colors[i], 2)
                    # 绘制轴标签
                    cv2.putText(frame, axis_labels[i], (end_point_2d[0] + 5, end_point_2d[1] + 5),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.4, colors[i], 1)
                    
                    # 使用向量的Z分量提供深度提示
                    # 如果 axis_vector[2] 是正数，表示该轴指向相机。
                    # 我们在Z轴末端画一个圆来可视化这一点。
                    if i == 2: # 只对Z轴 (法向量) 操作
                        # 当它越指向相机时，让圆更大更亮
                        radius = int(max(1, 4 * (axis_vector[2] + 1))) # 半径基于Z值缩放
                        color_intensity = int(128 + 127 * axis_vector[2])
                        cv2.circle(frame, end_point_2d, radius, (color_intensity, color_intensity, color_intensity), -1)

                # --- 显示 T 向量信息 ---
                T_str = f"T: [{T[0]:.2f}, {T[1]:.2f}, {T[2]:.2f}]"
                cv2.putText(frame, f"{hand_label}", (text_pos_x, h - 180), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                cv2.putText(frame, T_str, (text_pos_x, h - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            if len(hands.hands) > 0:
                for hand in hands.hands:
                    R_mat = np.array(hand.h[:9]).reshape((3, 3))
                    T_vec = np.array(hand.h[9:])
                    draw_pose_vectors(info_frame, R_mat, T_vec, hand.hand_label, (h_info, w_info))
            combined_frame = np.hstack((combined_frame, np.vstack((viz_img, info_frame)))) if viz_img is not None else combined_frame
            combined_frame = cv2.resize(combined_frame, (int(w * 1.5), int(h * 1.5)), interpolation=cv2.INTER_CUBIC)
            cv2.imshow('Camera Feed', combined_frame)
            if cv2.waitKey(1) == 27:
                self.get_logger().info("ESC key pressed, exiting...")
                self.cap.release()
                cv2.destroyAllWindows()
                rclpy.shutdown()

    def solve_pnp(self, kpts_2d, depth, frame, viz_img, hand_label):
        """
        :param kpts_2d : N x 2, array of camera coordinates
        :param depth   : h x w, depth image corresponding to the camera_kpts
        """

        def interpolate_and_get_3d_points(initial_kpts_2d, depth, density=10):
            """
            Interpolates additional 3D points based on initial 2D keypoints and depth map.

            initial_kpts_2d: n x 2, array of initial 2D keypoints (u, v) in the image.
            depth: h, w, array of depth values corresponding to the image.
            density: smaller values result in more interpolated points.

            :return: (all_kpts_2d, all_kpts_3d_cam)
                    all_kpts_2d: m x 2, array of all 2D keypoints after interpolation.
                    all_kpts_3d_cam: m x 3, array of 3D points in camera coordinates corresponding to all_kpts_2d.
            """
            if density < 0:
                kpts_3d = self.p2c_project(initial_kpts_2d, depth)
                return initial_kpts_2d, kpts_3d

            h, w = depth.shape
            
            # 使用凸包来定义插值区域
            try:
                hull = ConvexHull(initial_kpts_2d)
                # Delaunay三角剖分用于快速检查点是否在凸包内
                delaunay = Delaunay(initial_kpts_2d[hull.vertices])
            except Exception as e:
                print(f"无法创建凸包，将只使用原始点: {e}")
                # 如果点共线等无法形成凸包，则直接使用原始点
                kpts_3d = self.p2c_project(initial_kpts_2d, depth)
                return initial_kpts_2d, kpts_3d

            # 获取凸包的边界框
            min_u, min_v = np.min(initial_kpts_2d, axis=0).astype(int)
            max_u, max_v = np.max(initial_kpts_2d, axis=0).astype(int)

            # 生成插值候选点
            u_coords = np.arange(max(0, min_u), min(w, max_u), density)
            v_coords = np.arange(max(0, min_v), min(h, max_v), density)
            grid_u, grid_v = np.meshgrid(u_coords, v_coords)
            candidate_points = np.vstack([grid_u.ravel(), grid_v.ravel()]).T

            # 筛选出在凸包内的点
            points_in_hull_mask = delaunay.find_simplex(candidate_points) >= 0
            interpolated_points = candidate_points[points_in_hull_mask]

            # 合并原始点和插值点，并去除重复
            all_kpts_2d = np.vstack([initial_kpts_2d, interpolated_points])
            all_kpts_2d = np.unique(all_kpts_2d.astype(int), axis=0)
            
            # 反投影到3D相机坐标系
            all_kpts_3d_cam = self.p2c_project(all_kpts_2d, depth)
            
            # 过滤掉深度值为0或无效的点
            valid_mask = all_kpts_3d_cam[:, 2] > 0
            
            return all_kpts_2d[valid_mask], all_kpts_3d_cam[valid_mask]

        def solve_pnp_core(K, kpts_3d_obj, kpts_2d):
            """
            执行PnP算法来求解旋转和位移。

            :param kpts_3d_obj: 物体坐标系下的3D点。
            :param kpts_2d: 对应的2D像素点。
            :return: (success, R, T)
                    success: 布尔值，求解是否成功。
                    R: 3x3 旋转矩阵。
                    T: 3x1 位移向量。
            """
            # 确保数据类型正确
            kpts_3d_obj = np.ascontiguousarray(kpts_3d_obj).astype(np.float64)
            kpts_2d = np.ascontiguousarray(kpts_2d).astype(np.float64)
            
            if len(kpts_3d_obj) < 4:
                print("警告: PnP需要至少4个点，当前只有", len(kpts_3d_obj))
                return False, None, None

            success, rvec, tvec = cv2.solvePnP(
                kpts_3d_obj,
                kpts_2d,
                K,
                distCoeffs=None, # 假设没有畸变
                flags=cv2.SOLVEPNP_SQPNP # 一个快速且鲁棒的算法
            )
            
            if not success:
                return False, None, None
                
            R, _ = cv2.Rodrigues(rvec)
            T = tvec
            
            return True, R, T

        def calculate_reprojection_error(K, kpts_3d_obj, kpts_2d_original, R, T, depth_map, rgb_image, viz_img, hand_label):
            """
            计算位置、深度和颜色的重投影误差，并生成可视化图像。

            :param kpts_3d_obj: 物体坐标系下的3D点 (M x 3)。
            :param kpts_2d_original: 原始的2D像素点 (M x 2)。
            :param R: PnP求解出的旋转矩阵 (3x3)。
            :param T: PnP求解出的位移向量 (3x1)。
            :param depth_map: HxW 的Numpy数组，用于查询真实深度的深度图。
            :param rgb_image: HxW_x3 的Numpy数组，用于查询颜色和可视化的RGB图像。
            :return: (pos_err, depth_err, color_err, viz_img)
            """
            h, w, _ = rgb_image.shape
            
            # --- 共通计算 ---
            # 将3D物体点投影回2D图像平面，得到重投影的2D坐标
            reprojected_pts_2d, _ = cv2.projectPoints(kpts_3d_obj, R, T, K, None)
            reprojected_pts_2d = reprojected_pts_2d.reshape(-1, 2)
            
            # 将物体点通过求解出的位姿变换回相机坐标系，得到重投影的3D坐标
            reprojected_pts_3d_cam = (R @ kpts_3d_obj.T).T + T.flatten()

            # --- 1. 位置误差 (Positional Error) ---
            pos_errors = np.linalg.norm(kpts_2d_original - reprojected_pts_2d, axis=1)
            mean_pos_error = np.mean(pos_errors)

            # --- 2. 深度误差 (Depth Error) ---
            reprojected_depths = reprojected_pts_3d_cam[:, 2] # 模型预测的深度
            u_orig = kpts_2d_original[:, 0].astype(int)
            v_orig = kpts_2d_original[:, 1].astype(int)
            
            # 过滤掉图像范围外的点
            valid_mask_pos = (u_orig >= 0) & (u_orig < w) & (v_orig >= 0) & (v_orig < h)
            gt_depths = depth_map[v_orig[valid_mask_pos], u_orig[valid_mask_pos]]
            
            # 过滤掉深度图中无效的深度值 (例如0)
            valid_mask_depth = gt_depths > 0
            
            if np.sum(valid_mask_depth) > 0:
                # 只对同时在图像内且深度有效的点计算误差
                final_valid_depth_indices = np.where(valid_mask_pos)[0][valid_mask_depth]
                depth_errors = np.abs(gt_depths[valid_mask_depth] - reprojected_depths[final_valid_depth_indices])
                mean_depth_error = np.mean(depth_errors)
            else:
                mean_depth_error = -1.0 # 表示无法计算

            # --- 3. 颜色误差 (Color Error) ---
            u_reproj = reprojected_pts_2d[:, 0].astype(int)
            v_reproj = reprojected_pts_2d[:, 1].astype(int)

            # 确保原始点和重投影点都在图像范围内
            valid_mask_orig = (u_orig >= 0) & (u_orig < w) & (v_orig >= 0) & (v_orig < h)
            valid_mask_reproj = (u_reproj >= 0) & (u_reproj < w) & (v_reproj >= 0) & (v_reproj < h)
            final_valid_mask_color = valid_mask_orig & valid_mask_reproj
            
            if np.sum(final_valid_mask_color) > 0:
                colors_orig = rgb_image[v_orig[final_valid_mask_color], u_orig[final_valid_mask_color]]
                colors_reproj = rgb_image[v_reproj[final_valid_mask_color], u_reproj[final_valid_mask_color]]
                # 计算L1范数（平均绝对误差），对颜色差异更直观
                color_errors = np.mean(np.abs(colors_orig.astype(float) - colors_reproj.astype(float)), axis=1)
                mean_color_error = np.mean(color_errors)
            else:
                mean_color_error = -1.0 # 表示无法计算

            # --- 4. 可视化 ---
            for i in range(len(kpts_2d_original)):
                p_orig = tuple(kpts_2d_original[i].astype(int))
                p_reproj = tuple(reprojected_pts_2d[i].astype(int))
                cv2.circle(viz_img, p_orig, 4, (0, 255, 0), -1)      # 绿色: 原始点
                cv2.circle(viz_img, p_reproj, 4, (0, 0, 255), -1)  # 红色: 重投影点
                cv2.line(viz_img, p_orig, p_reproj, (255, 255, 0), 1)

            # 在图像上标注误差信息
            if hand_label == "Left":
                label_pos = 10
                cv2.putText(viz_img, f"Pos Err: {mean_pos_error:.4f} px", (label_pos, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Depth Err: {mean_depth_error:.4f}", (label_pos, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Color Err: {mean_color_error:.4f}", (label_pos, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Num of Pts: {len(palm_kpts_2d)}", (label_pos, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
            elif hand_label == "Right":
                label_pos = w - 200
                cv2.putText(viz_img, f"Pos Err: {mean_pos_error:.4f} px", (label_pos, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Depth Err: {mean_depth_error:.4f}", (label_pos, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Color Err: {mean_color_error:.4f}", (label_pos, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(viz_img, f"Num of Pts: {len(palm_kpts_2d)}", (label_pos, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
            return viz_img

        def define_local_coordinate_system(
            wrist_pt,
            index_finger_pt,
            middle_finger_pt,
            ring_finger_pt,
            all_kpts_3d_cam,
            hand_label
        ):
            """
            根据给定的3D关键点，重建一个与Inspire Hand URDF中`hand_base_link`
            定义完全一致的局部坐标系。

            URDF坐标系规则 (当手掌朝前，手指朝上时):
            - 局部 +Y (Local +Y): 指向世界坐标系的下方。
            - 局部 +Z (Local +Z): 指向世界坐标系的左方。
            - 局部 +X (Local +X): 指向世界坐标系的后方。

            此函数通过以下步骤实现：
            1. 使用 "从中指根指向手腕的向量" 来确定世界的“下方”方向 (Y_local)。
            2. 使用 "从无名指根指向食指根的向量" 来确定世界的“左方”方向 (Z_local)。
            3. 通过叉乘 Y x Z 计算出X轴，确保右手法则。

            :param wrist_pt: shape(3,) 的Numpy数组，手腕的3D坐标。
            :param middle_finger_mcp_pt: shape(3,) 的Numpy数组，中指根部掌骨关节(MCP)的3D坐标。
            :param index_finger_mcp_pt: shape(3,) 的Numpy数组，食指根部MCP的3D坐标。
            :param ring_finger_mcp_pt: shape(3,) 的Numpy数组，无名指根部MCP的3D坐标。
            :param all_kpts_3d_cam: Mx3 的Numpy数组，所有点在相机坐标系下的坐标。
            :return: Mx3 的Numpy数组，所有点在重建的URDF本地坐标系下的坐标。
            """
            # 1. 设置原点
            origin = np.array(wrist_pt).flatten()

            # 2. 确定本地 Y 轴 (Local +Y -> 世界下方)
            # URDF中Y轴指向下方，与从“中指根”到“手腕”的向量方向一致。
            z_axes = np.array(wrist_pt).flatten() - np.array(middle_finger_pt).flatten()
            z_axes = z_axes / np.linalg.norm(z_axes)

            # 3. 确定本地 Y 轴 (Local +Y -> 世界左方)
            # URDF中Y轴指向左方，与从“无名指根”到“食指根”的向量方向一致。
            y_axes = np.array(ring_finger_pt).flatten() - np.array(index_finger_pt).flatten()
            if hand_label == "Left":
                y_axes = -y_axes
            y_axes = y_axes - np.dot(y_axes, z_axes) * z_axes
            y_axes = y_axes / np.linalg.norm(y_axes)

            # 4. 确定本地 X 轴 (Local +X -> 世界后方)
            # 通过叉乘 Y x Z 来保证右手法则。
            # (向下) x (向左) = (向后)  <-- 这符合右手法则
            x_axes = np.cross(z_axes, y_axes)

            # 5. 构建旋转矩阵
            # 每一行是本地坐标系轴在相机坐标系下的表示
            rotation_cam_to_local = np.array([x_axes, y_axes, z_axes])

            # 6. 计算所有点在本地坐标系下的坐标
            kpts_3d_obj = (all_kpts_3d_cam - origin) @ rotation_cam_to_local.T

            return kpts_3d_obj, origin, rotation_cam_to_local


        # --- 步骤 1: 插值并获取3D点 ---
        initial_kpts_2d = np.array([kpts_2d[0], kpts_2d[5], kpts_2d[9], kpts_2d[13], kpts_2d[17]])  # n x 2
        palm_kpts_2d, palm_kpts_3d_cam = interpolate_and_get_3d_points(initial_kpts_2d, depth, density=-1)
        all_kpts_3d_cam = self.p2c_project(np.array(kpts_2d), depth)

        # --- 步骤 2: 定义本地坐标系并转换 ---
        assert len(palm_kpts_2d) >= 3, "没有足够的点来定义坐标系。"
        palm_3d_kpts_obj, origin, rotation_cam_to_local = define_local_coordinate_system(
            palm_kpts_3d_cam[0], palm_kpts_3d_cam[1], palm_kpts_3d_cam[2], palm_kpts_3d_cam[3], palm_kpts_3d_cam, hand_label
        )
        all_3d_kpts_obj = (all_kpts_3d_cam - origin) @ rotation_cam_to_local.T

        # --- 步骤 3: 执行PnP求解姿态 ---
        success, R, T = solve_pnp_core(self.K, palm_3d_kpts_obj, palm_kpts_2d)
        assert success, "PnP求解失败，可能是点数不足或数据不合适。"
        
        # --- 步骤 4: 计算重投影误差 ---
        viz_img = calculate_reprojection_error(
            self.K,
            palm_3d_kpts_obj,
            palm_kpts_2d,
            R,
            T,
            depth,
            frame,
            viz_img,
            hand_label
        )
        return R, T, viz_img, all_3d_kpts_obj

    def p2c_project(self, kpts_2d, depth_map):
        u = kpts_2d[:, 0]
        v = kpts_2d[:, 1]
        
        depths = depth_map[v.astype(int), u.astype(int)].flatten()
        
        z = depths
        x = (u - self.cx) * z / self.fx
        y = (v - self.cy) * z / self.fy
        
        return np.vstack([x, y, z]).T

    def calculate_finger_angles(self, camera_kpts):
        """Calculates the angles of the finger joints and maps them to robot hand's DoF."""

        def calculate_angle(v1, v2):
            """Calculates the angle between two vectors."""
            v1_normalized = v1 / np.linalg.norm(v1)
            v2_normalized = v2 / np.linalg.norm(v2)
            dot_product = np.dot(v1_normalized, v2_normalized)
            angle = np.arccos(np.clip(dot_product, -1.0, 1.0))
            angle = np.rad2deg(angle)
            if angle > 30:
                angle = angle * 2
            # if 90 < angle < 180:
            #     angle = 180 - angle
            return angle

        angles = {}

        # Calculate palm normal vector using normalized coordinates
        palm = camera_kpts[5] - camera_kpts[17]
        
        # Calculate bending angles for fingers
        for finger, definition in self.finger_definitions.items():
            limit = self.joint_limits[finger]
            finger_vector = camera_kpts[definition[1]] - camera_kpts[definition[0]]
            root_vector = camera_kpts[definition[1]] - camera_kpts[0]
            if finger == "thumb_pitch":
                bending_angle = np.clip(calculate_angle(finger_vector, palm) - 40, 0, 40)  # 40 is the maximum angle of my thumb opening
            else:
                bending_angle = np.clip(calculate_angle(finger_vector, root_vector), 0, 90)
            mapped_angle = np.interp(bending_angle, [0, 90], [limit[0], limit[1]])
            angles[finger] = mapped_angle
                
        return angles

def main(args=None):
    rclpy.init(args=args)
    track_hand_node = HandTrackerNode()
    rclpy.spin(track_hand_node)
    track_hand_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
