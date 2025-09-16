from isaacsim.examples.interactive.base_sample import BaseSample
from isaacsim.core.utils.types import ArticulationAction
from isaacsim.core.utils.stage import add_reference_to_stage
from isaacsim.core.api.robots import Robot
import os
import numpy as np
import carb

class HelloWorld(BaseSample):
    def __init__(self) -> None:
        super().__init__()
        self.ASSET_PATH = os.path.expanduser(
            "~/isaacsim/assets/dex-urdf/robots/hands/inspire_hand/inspire_hand_right/inspire_hand_right.usd"
        )
        # The path where we load the asset is ALSO the root of the articulation.
        self.ROBOT_PRIM_PATH = "/World/inspire_hand_right"
        self.ROBOT_NAME = "my_inspire_hand"
        self._robot = None
        
        # Define joint limits for the hand
        self.joint_limits = {
            'index_proximal': (0, 84),
            'middle_proximal': (0, 84),
            'pinky_proximal': (0, 84),
            'ring_proximal': (0, 84),
            'thumb_proximal_yaw': (0, 74),
            'thumb_proximal_pitch': (0, 34),

            'index_intermediate': (0, 0),
            'middle_intermediate': (0, 0),
            'pinky_intermediate': (0, 0),
            'ring_intermediate': (0, 0),
            'thumb_intermediate': (0, 0),
            'thumb_distal': (0, 0),
        }
        return

    def setup_scene(self):
        world = self.get_world()
        world.scene.add_default_ground_plane()

        add_reference_to_stage(usd_path=self.ASSET_PATH, prim_path=self.ROBOT_PRIM_PATH)
        robot = world.scene.add(Robot(prim_path=self.ROBOT_PRIM_PATH, name=self.ROBOT_NAME))
        print("Num of degrees of freedom before first reset: " + str(robot.num_dof)) # prints None
        return

    async def setup_post_load(self):
        self._world = self.get_world()
        self._world.get_physics_context().set_gravity(0.)
        self._robot = self._world.scene.get_object(self.ROBOT_NAME)
        self._controllable_joint_indices = [0, 1, 2, 3, 4, 5]  # Proximal joints
        self._num_dof = self._robot.num_dof

        if self._robot is None:
            carb.log_error(f"Failed to create Robot view for prim at '{self.ROBOT_PRIM_PATH}'")
            return
        
        # The robot should now be correctly initialized.
        if self._num_dof is not None and self._num_dof > 0:
            print(f"DoF after reset: {self._num_dof}")
            
            # Get the articulation controller for controlling the hand
            self._hand_articulation_controller = self._robot.get_articulation_controller()
            
            # Add a physics callback to control the hand
            self._world.add_physics_callback("hand_control", callback_fn=self.control_hand)
            
            # Initialize control variables
            self._step_counter = 0
        else:
            carb.log_error("Robot has been initialized, but no valid DoF found.")
        return

    def get_fist_pose(self):
        fist_positions = np.zeros((self._num_dof, ), dtype=np.float32)

        for i, joint_name in enumerate(self.joint_limits.keys()):
            max_deg = self.joint_limits[joint_name][1]
            fist_positions[i] = max_deg
        return fist_positions

    def get_open_pose(self):
        open_positions = np.zeros((self._num_dof, ), dtype=np.float32)
        return open_positions

    def control_hand(self, step_size):
        """Control function called every physics step"""
        if not hasattr(self, '_hand_articulation_controller'):
            return
            
        self._step_counter += 1
        
        cycle_steps = 180
        
        if (self._step_counter // cycle_steps) % 2 == 0:
            # Make a fist
            target_positions = self.get_fist_pose()
        else:
            # Open hand
            target_positions = self.get_open_pose()
            
        # Apply the target positions using position control
        self._hand_articulation_controller.apply_action(
            ArticulationAction(
                joint_positions=np.deg2rad(target_positions),
                joint_efforts=None,
                joint_velocities=None
            )
        )
        
        # Print current joint positions every 60 steps (once per second)
        if self._step_counter % 60 == 0:
            current_degrees = np.rad2deg(self._robot.get_joint_positions())
            if current_degrees is not None:
                print(f"Current joint positions (degrees): {current_degrees}")
        
        return