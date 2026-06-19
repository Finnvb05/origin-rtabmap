### Integrating the OAK4D onto the Avular Origin One for comparison with the RealSense D435f

This repository contains files to start RTAB-mapping on the Avular Origin One. The file structure is as follows: \
OAK4D configuration files: The driver launch file and .yaml file for starting the OAK4D. \
RTAB-map code: ROS2 launch files for starting the RTAB-map process with the OAK4D and RealSense D435f respectively. \
RTAB-map databases: The databases which resulted from the experiment. \
OAK4D mount.stl: The stl file for the mount with which the OAK4D was attatched to the Origin one.

To launch and use RTAB-map, please follow the instructions for each camera respectively \
**OAK4D**
1. Launch oak_remap.launch.py using *ros2 launch oak_bringup oak_remap.launch.py*, only required for live mapping. When mapping from a bag replay, skip this step and launch the lidar relay using *python3 ~/ws/src/oak_bringup/oak_bringup/lidar_relay.py* instead (filepath may vary)
2. Wait for the light on the OAK4D to turn green
3. Launch RTAB-map using *ros2 launch oak_bringup rtabmap_oak.launch.py*
4. RTAB-map should start running, press CTRL+C to stop the process and save the database

**RealSense D435f**
1. Launch the seperate lidar relay using *python3 ~/ws/src/oak_bringup/oak_bringup/lidar_relay.py* (filepath may vary)
2. Launch RTAB-map using *ros2 launch oak_bringup rtabmap_realsense.launch.py*
3. RTAB-map should start running, press CTRL+C to stop the process and save the database

For ROS bag replay, complete all above steps before replaying the bag.
