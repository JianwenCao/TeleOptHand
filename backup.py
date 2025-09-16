import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from interfaces.msg import Hands
from isaacsim import SimulationApp
simulation_app = SimulationApp({"headless": False})
from isaacsim.core.api import World
from isaacsim.core.utils.stage import add_reference_to_stage
from isaacsim.core.utils.types import ArticulationAction
from isaacsim.core.utils.viewports import set_camera_view
from isaacsim.core.api.robots import Robot
from isaacsim.sensors.camera import Camera
from omni.usd import get_context
import os
import numpy as np
import threading
from scipy.spatial.transform import Rotation


class HandSimulatorNode(Node):
    def __init__(self):
        super().__init__('hand_simulator')

        self.subscription = self.create_subscription(
            Hands, 
            'hand_tracker_node_publish', 
            self.ros_listener_callback, 
            qos_profile=qos_profile_sensor_data
        )
        self.get_logger().info("SUBSCRIPTION CREATED: hand_tracker_node_publish")

        # --- 资源路径和名称定义 ---
        self.LEFT_PATH = os.path.expanduser("~/isaacsim/assets/dex-urdf/robots/hands/inspire_hand/inspire_hand_left/inspire_hand_left.usd")
        self.RIGHT_PATH = os.path.expanduser("~/isaacsim/assets/dex-urdf/robots/hands/inspire_hand/inspire_hand_right/inspire_hand_right.usd")
        self.LEFT_PRIM_PATH = "/World/inspire_hand_left"
        self.LEFT_NAME = "my_inspire_hand_left"
        self.RIGHT_PRIM_PATH = "/World/inspire_hand_right"
        self.RIGHT_NAME = "my_inspire_hand_right"
        self.GROUND_PRIM_PATH = "/World/defaultGroundPlane"
        self.CAMERA_PRIM_PATH = "/World/Camera"
        
        # --- Isaac Sim 场景设置 ---
        self.simulation_app = simulation_app
        self.world = World(stage_units_in_meters=1.0)
        self.world.scene.add_default_ground_plane(prim_path=self.GROUND_PRIM_PATH)
        self.world.get_physics_context().set_gravity(9.8)
        
        # --- 步骤 1: 将所有物体加载到场景中 ---
        add_reference_to_stage(usd_path=self.LEFT_PATH, prim_path=self.LEFT_PRIM_PATH)
        add_reference_to_stage(usd_path=self.RIGHT_PATH, prim_path=self.RIGHT_PRIM_PATH)
        
        self.left_hand = self.world.scene.add(Robot(prim_path=self.LEFT_PRIM_PATH, name=self.LEFT_NAME))
        self.right_hand = self.world.scene.add(Robot(prim_path=self.RIGHT_PRIM_PATH, name=self.RIGHT_NAME))
        
        # --- 步骤 2: 添加相机到场景中（在reset之前） ---
        self.camera_eye = np.array([-4, 0.0, 2.0])  # 相机位置
        self.camera_look_at = np.array([0.0, 0.0, 1.0])
        set_camera_view(
            eye=self.camera_eye,
            target=self.camera_look_at,
            camera_prim_path="/OmniverseKit_Persp"  # 使用主视窗相机
        )
        self.camera = self.world.scene.add(
            Camera(
                prim_path=self.CAMERA_PRIM_PATH,
                position=self.camera_eye,  # 相机位置
                orientation=np.array([0.0, 1.0, 0.0, 0.0]),  # 四元数 (x, y, z, w)
                resolution=(640, 480),  # 分辨率
            )
        )

        # --- 步骤 3: 初始化世界，让所有物体就位到它们的默认位置 ---
        self.world.reset()

        # --- 步骤 4: 在世界初始化后，再移动物体到你想要的位置 ---
        self.left_init = np.array([0.0, 0.25, 1])
        self.right_init = np.array([0.0, -0.25, 1])
        self.left_offset = np.array([3.5, 0.25, -1])
        self.right_offset = np.array([3.5, -0.25, -1])
        self.left_hand.set_world_pose(position=self.left_init)
        self.right_hand.set_world_pose(position=self.right_init)

        # --- 步骤 5: 获取控制器并设置后续的回调 ---
        self.left_hand_articulation_controller = self.left_hand.get_articulation_controller()
        self.right_hand_articulation_controller = self.right_hand.get_articulation_controller()
        self.left_count = 1
        self.right_count = 1
        self.last_valid_quat = None
        self.quat_ema_alpha = 0.1 
        
        self.latest_left_angles = None
        self.latest_right_angles = None
        self.latest_left_H = None
        self.latest_right_H = None
        self.data_lock = threading.Lock()

        self.world.add_physics_callback("hand_control_step", callback_fn=self.physics_step_callback)
        self.get_logger().info("NODE INITIALIZED: HandSimulatorNode")

    def ros_listener_callback(self, msg):
        for hand in msg.hands:
            target_positions_from_msg = np.array([
                hand.index, hand.middle, hand.pinky, hand.ring, 
                hand.thumb_yaw, hand.thumb_pitch, 
                0, 0, 0, 0, 0, 0
            ])
            # self.get_logger().info(f"I am listening: {target_positions_from_msg[:6]}, wrist: {hand.wrist}")
            
            with self.data_lock:
                if hand.hand_label == "Left":
                    self.latest_left_angles = target_positions_from_msg
                    self.latest_left_H = hand.h
                if hand.hand_label == "Right":
                    self.latest_right_angles = target_positions_from_msg
                    self.latest_right_H = hand.h

    def physics_step_callback(self, step_size):
        with self.data_lock:
            left_angles = self.latest_left_angles
            right_angles = self.latest_right_angles
            left_R, left_T = (np.array(self.latest_left_H[:9]).reshape(3, 3), np.array(self.latest_left_H[9:12]).reshape(3, 1)) if self.latest_left_H is not None else (None, None)
            right_R, right_T = (np.array(self.latest_right_H[:9]).reshape(3, 3), np.array(self.latest_right_H[9:12]).reshape(3, 1)) if self.latest_right_H is not None else (None, None)
            self.latest_left_angles = None
            self.latest_right_angles = None
            self.latest_left_H = None
            self.latest_right_H = None

        # -- 处理左手 --
        if left_angles is not None:
            self.left_hand_articulation_controller.apply_action(
                ArticulationAction(
                    joint_positions=np.deg2rad(left_angles),
                )
            )
            
            left_R, left_T = self.transform_real_to_sim_pose(left_R, left_T)
            left_T += self.left_offset  # 确保左手位置在初始位置附近
            if self.left_count % 30 == 0:
                self.left_hand.set_world_pose(position=left_T, orientation=left_R)
            else:
                self.left_hand.set_world_pose(position=left_T)

            self.left_count += 1

        # -- 处理右手 --
        if right_angles is not None:
            self.right_hand_articulation_controller.apply_action(
                ArticulationAction(
                    joint_positions=np.deg2rad(right_angles),
                )
            )

            right_R, right_T = self.transform_real_to_sim_pose(right_R, right_T)
            right_T += self.right_offset  # 确保右手位置在初始位置附近
            if self.right_count % 30 == 0:
                self.right_hand.set_world_pose(position=right_T, orientation=right_R)
            else:
                self.right_hand.set_world_pose(position=right_T)

            self.right_count += 1
    
    def transform_real_to_sim_pose(self, R_real, T_real):
        """
        将真实相机坐标系下的姿态(R, T)转换为仿真世界坐标系下的姿态。
        *** 此版本使用 camera.get_world_pose() 以获得更高的代码简洁性和健壮性 ***

        :param R_real: 3x3 旋转矩阵，来自PnP，在真实相机坐标系下。
        :param T_real: 3x1 位移向量，来自PnP，在真实相机坐标系下。
        :return: (final_position, final_orientation_quat)
                final_position: 1x3 numpy array，在仿真世界中的位置。
                final_orientation_quat: 1x4 numpy array (x,y,z,w)，在仿真世界中的姿态。
        """
        # --- 步骤 1: 定义坐标系交换/旋转矩阵 ---
        R_swap = np.array([
            [0, 0, 1],
            [-1, 0, 0],
            [0, -1, 0]
        ])
        # R_swap = np.array([
        #     [1, 0, 0],
        #     [0, -1, 0],
        #     [0, 0, -1]
        # ])

        # --- 步骤 2: 转换相对姿态到仿真坐标约定 ---
        T_sim_relative = R_swap @ T_real.reshape(3, 1)
        R_sim_relative = R_swap @ R_real

        # 构建手在仿真相机坐标系下的4x4变换矩阵
        Transform_Hand_in_SimCam = np.identity(4)
        Transform_Hand_in_SimCam[:3, :3] = R_sim_relative
        Transform_Hand_in_SimCam[:3, 3] = T_sim_relative.flatten()

        # --- 步骤 3: 直接获取仿真相机的世界姿态矩阵 ---
        # ===> 这是核心改动，使用高级API <===
        cam_pos, cam_quat = self.camera.get_world_pose()
        
        # 从位置和四元数构建4x4变换矩阵
        # T = np.array([
        #     [0, -1, 0],
        #     [0, 0, 1],
        #     [-1, 0, 0]
        # ])
        T = np.identity(3)
        # T = np.array([
        #     [-1,  0,  0],
        #     [ 0,  1,  0],
        #     [ 0,  0, -1]
        # ])
        
        Transform_SimCam_in_SimWorld = np.identity(4)
        Transform_SimCam_in_SimWorld[:3, 3] = cam_pos
        Transform_SimCam_in_SimWorld[:3, :3] = Rotation.from_quat(cam_quat).as_matrix()

        # --- 步骤 4: 链式组合，得到最终变换 ---
        Final_Transform_Hand_in_SimWorld = Transform_SimCam_in_SimWorld @ Transform_Hand_in_SimCam

        # --- 步骤 5: 从最终变换矩阵中提取位移和四元数 ---
        final_position = Final_Transform_Hand_in_SimWorld[:3, 3]
        final_orientation_quat = Rotation.from_matrix(Final_Transform_Hand_in_SimWorld[:3, :3]).as_quat()

        # # --- 修复 3: 对输出的四元数进行指数移动平均(EMA)平滑 ---
        # if self.last_valid_quat is None:
        #     self.last_valid_quat = final_orientation_quat
        
        # # 为保证稳定插值，确保两个四元数在同一个半球
        # if np.dot(final_orientation_quat, self.last_valid_quat) < 0:
        #     final_orientation_quat *= -1

        # # 应用EMA
        # final_orientation_quat = (1 - self.quat_ema_alpha) * self.last_valid_quat + self.quat_ema_alpha * final_orientation_quat
        # final_orientation_quat /= np.linalg.norm(final_orientation_quat) # 重新归一化
        
        # self.last_valid_quat = final_orientation_quat

        return final_orientation_quat, final_position

def main(args=None):
    rclpy.init(args=args)
    hand_simulator = HandSimulatorNode()
    
    spin_thread = threading.Thread(target=rclpy.spin, args=(hand_simulator,))
    spin_thread.start()
    print("ROS SPIN THREAD STARTED")

    try:
        while simulation_app.is_running():
            hand_simulator.world.step(render=True)
            if not hand_simulator.world.is_playing():
                hand_simulator.world.play()

    except KeyboardInterrupt:
        print("SHUTTING DOWN")
    finally:
        simulation_app.close()
        rclpy.shutdown()
        spin_thread.join()
        hand_simulator.destroy_node()

if __name__ == '__main__':
    main()