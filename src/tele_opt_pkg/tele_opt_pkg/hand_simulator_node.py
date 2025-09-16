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
        self.camera_eye = np.array([-1.0, 0.0, 1.0])  # 相机位置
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
                orientation=np.array([0.5, -0.5, -0.5, 0.5]),
            )
        )
        self.R_Cr2Cs = np.array([
            [1, 0, 0],
            [0, -1, 0],
            [0, 0, -1]
        ])
        cam_quat_wxyz = self.camera.get_world_pose()[1]
        cam_quat_xyzw = np.array([cam_quat_wxyz[1], cam_quat_wxyz[2], cam_quat_wxyz[3], cam_quat_wxyz[0]])
        self.R_Cs2Ws = Rotation.from_quat(cam_quat_xyzw).as_matrix()
        print(f"Camera orientation in world frame: {self.R_Cs2Ws}")

        # --- 步骤 3: 初始化世界，让所有物体就位到它们的默认位置 ---
        self.world.reset()

        # --- 步骤 4: 在世界初始化后，再移动物体到你想要的位置 ---
        self.left_init = np.array([0., 0.25, 0.])
        self.right_init = np.array([0., -0.25, 0.])
        self.left_off = np.array([1.6, 0.25, 0.])
        self.right_off = np.array([1.6, -0.25, 0.])
        self.left_hand.set_world_pose(position=self.left_init)
        self.right_hand.set_world_pose(position=self.right_init)

        # --- 步骤 5: 获取控制器并设置后续的回调 ---
        self.left_hand_articulation_controller = self.left_hand.get_articulation_controller()
        self.right_hand_articulation_controller = self.right_hand.get_articulation_controller()
        self.left_count = 1
        self.right_count = 1
        self.accu_left_rot = None
        self.accu_right_rot = None
        self.accu_left_tra = None
        self.accu_right_tra = None
        self.ema_alpha = 0.5
        self.ema_gap = 3
        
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

            self.accu_left_rot = left_R if self.accu_left_rot is None else self.smooth_rotation(left_R, self.accu_left_rot)
            self.accu_left_tra = left_T if self.accu_left_tra is None else self.smooth_translation(left_T, self.accu_left_tra)
            left_R = self.accu_left_rot
            left_T = self.accu_left_tra
            left_R, left_T = self.transform_real_to_sim_pose(left_R, left_T)
            
            self.left_hand.set_world_pose(position=left_T + self.left_off, orientation=left_R)
            if self.left_count % self.ema_gap == 0:
                self.accu_left_rot = None
                self.accu_left_tra = None

            self.left_count += 1

        # -- 处理右手 --
        if right_angles is not None:
            self.right_hand_articulation_controller.apply_action(
                ArticulationAction(
                    joint_positions=np.deg2rad(right_angles),
                )
            )
            self.accu_right_rot = right_R if self.accu_right_rot is None else self.smooth_rotation(right_R, self.accu_right_rot)
            self.accu_right_tra = right_T if self.accu_right_tra is None else self.smooth_translation(right_T, self.accu_right_tra)
            right_R = self.accu_right_rot
            right_T = self.accu_right_tra
            right_R_quat, right_T = self.transform_real_to_sim_pose(right_R, right_T)

            self.right_hand.set_world_pose(position=right_T + self.right_off, orientation=right_R_quat)
            if self.right_count % self.ema_gap == 0:
                self.accu_right_rot = None
                self.accu_right_tra = None
                
            self.right_count += 1

    def smooth_rotation(self, R, accum_rot):
        euler_angles = Rotation.from_matrix(R).as_euler('xyz', degrees=True)
        accum_angles = Rotation.from_matrix(accum_rot).as_euler('xyz', degrees=True)
        ema_angles = self.ema_alpha * accum_angles + (1 - self.ema_alpha) * euler_angles
        return Rotation.from_euler('xyz', ema_angles, degrees=True).as_matrix()
    
    def smooth_translation(self, T, accum_tra):
        ema_tra = self.ema_alpha * accum_tra + (1 - self.ema_alpha) * T
        return ema_tra

    def transform_real_to_sim_pose(self, R_Or2Cr, T_Or2Cr):
        T = - 3 * self.R_Cs2Ws @ self.R_Cr2Cs @ T_Or2Cr.reshape(3, 1) + self.camera.get_world_pose()[0].reshape(3, 1)
        R = self.R_Cs2Ws @ self.R_Cr2Cs @ R_Or2Cr

        R = Rotation.from_matrix(R).as_quat()
        R = np.array([R[-1], R[0], R[1], R[2]])
        R = R / np.linalg.norm(R)

        return R, T.flatten()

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