# TeleOptHand: A Vision-Based Real-Time Hand Teleoperation Simulation Platform

TeleOptHand is a ROS2-based project for real-time hand tracking and robotic hand simulation. It captures a user's hand gestures using a standard webcam, performs 3D pose estimation with advanced computer vision techniques, and drives a pair of dexterous robotic hands in the NVIDIA Isaac Sim physics environment to replicate the operator's movements in real-time.

![Project Showcase](demo.png)

## ✨ Key Features

- **Real-Time Hand Tracking**: Employs the MediaPipe framework for efficient and accurate detection of 21 keypoints on up to two hands using a standard webcam.
- **Accurate 3D Pose Estimation**: Combines the [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) model for depth estimation with the `solvePnP` algorithm to precisely calculate the 6-DoF pose (rotation and translation) of the palm in the camera's coordinate frame.
- **High-Fidelity Physics Simulation**: Drives a pair of high-precision [Inspire Hand](https://www.inspire-robot.com/) models in the NVIDIA Isaac Sim environment, enabling real-time replication of tracked human hand motions.
- **Modular ROS2 Architecture**: Utilizes the ROS2 publisher/subscriber model to decouple the vision perception module (`hand_tracker_node`) from the physics simulation module (`hand_simulator_node`), resulting in a clean and extensible architecture.
- **Rich Visualization Interface**: Provides an integrated display window that includes:
    - Live camera feed with MediaPipe skeleton overlay.
    - Depth estimation heat map.
    - PnP reprojection error visualization (original points, reprojected points, and error lines).
    - The hand's pose (rotation matrix and translation vector) relative to the camera.

## 📂 Project Structure

This project is a standard ROS2 workspace. The core logic resides within the `tele_opt_pkg` package.

```
TeleOptHand/
├── src/
│   ├── interfaces/             # Contains custom ROS2 messages (Hands.msg, HandData.msg)
│   └── tele_opt_pkg/
│       └── tele_opt_pkg/
│           ├── hand_tracker_node.py    # ROS2 Publisher: Handles vision processing
│           └── hand_simulator_node.py  # ROS2 Subscriber: Manages the Isaac Sim simulation
├── environment.yml             # Conda environment definition
└── ...
```

## 🛠️ System Requirements

### Hardware
- A PC with a high-performance NVIDIA GPU (Need to pass IsaacSim check).
- A standard USB webcam.

### Software
- Ubuntu 20.04 / 22.04
- ROS2 Foxy / Humble
- **NVIDIA Isaac Sim**: Version 2022.2.1 or compatible.
- **Conda / Mamba**: For environment management. All Python dependencies are specified in the `environment.yml` file.

## 🚀 Installation and Running Guide

The installation process is broken down into clear, sequential steps.

### Step 1: Clone the Repository

First, clone the project from GitHub.

```bash
git clone https://github.com/JianwenCao/TeleOptHand.git
cd TeleOptHand
```

### Step 2: Create and Activate the Conda Environment

This project uses Conda to manage its Python dependencies. The `environment.yml` file contains all the necessary packages.

```bash
# It is highly recommended to use Mamba for a faster installation
conda install mamba -n base -c conda-forge

# Create the environment using the provided file
mamba env create -f environment.yml
```

Once the environment is created, activate it:

```bash
conda activate teleop
```

### Step 3: Build the ROS2 Workspace

With the Conda environment activated, build the ROS2 packages using `colcon`.

```bash
colcon build
```

### Step 4: Configure the Isaac Sim Environment

1.  Ensure you have NVIDIA Isaac Sim installed correctly.
2.  Download the Inspire Hand USD models and place them in the path specified within `hand_simulator_node.py`. The default expected paths are:
    - `~/isaacsim/assets/dex-urdf/robots/hands/inspire_hand/inspire_hand_left/inspire_hand_left.usd`
    - `~/isaacsim/assets/dex-urdf/robots/hands/inspire_hand/inspire_hand_right/inspire_hand_right.usd`

### Step 5: Run the Application

You will need **two separate terminals** to launch the vision and simulation nodes. Make sure the `teleop` conda environment is activated in both.

**Terminal 1: Launch the Vision Tracker Node (`hand_tracker_node`)**

```bash
# Activate conda environment
conda activate teleop

# Source the ROS2 workspace
source install/setup.bash

# Run the publisher node
ros2 run tele_opt_pkg hand_tracker_node
```
A window should pop up, displaying the live camera feed and debugging visuals.

**Terminal 2: Launch the Isaac Sim Simulation Node (`hand_simulator_node`)**

```bash
# Navigate to your Isaac Sim installation directory
cd /path/to/your/isaac-sim

# IMPORTANT: Use Isaac Sim's bundled python.sh, which will respect the activated Conda environment
./python.sh ~/path/to/TeleOptHand/src/tele_opt_pkg/tele_opt_pkg/hand_simulator_node.py
```
The Isaac Sim application will launch. When you place your hands in the camera's view, the simulated hands should begin to mirror your movements.

## 📈 Future Work

- [ ] Implement physical interaction (e.g., grasping, pushing) between the hands and objects in the simulation.
- [ ] Refine the coordinate transformation pipeline for a more accurate real-to-sim mapping.
- [ ] Create a ROS2 launch file to start all nodes with a single command.
- [ ] Evaluate and integrate alternative 3D pose estimation algorithms for improved performance or accuracy.

## 🙏 Acknowledgements

This project is built upon the following fantastic open-source projects and tools:
- [ROS2](https://ros.org/)
- [NVIDIA Isaac Sim](https://developer.nvidia.com/isaac-sim)
- [Google MediaPipe](https://google.github.io/mediapipe/)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index)
- [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2)