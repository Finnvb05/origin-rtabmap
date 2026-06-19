from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

# Launch file for the OAK-D camera depthai drivers.

def generate_launch_description():
    depthai_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('depthai_ros_driver_v3'),
                'launch',
                'driver.launch.py'
            )
        ),
        launch_arguments={
            'camera.i_ip': '192.168.100.13',
            'name': 'oak',
            'params_file': '/home/user/ws/src/oak_bringup/config/yolo_spatial.yaml',
        }.items()
    )

    static_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='oak_static_tf',
        arguments=[
            '--x', '0.383',
            '--y', '0.025',
            '--z', '0.15625',
            '--roll', '0',
            '--pitch', '0',
            '--yaw', '0',
            '--frame-id', 'main_body',
            '--child-frame-id', 'oak_parent_frame'
        ]
    )

    # LiDAR comes in as BEST_EFFORT; relay it and publish as BEST_EFFORT
    # so that downstream nodes (RTAB-Map) can match with qos_scan_cloud=2
    remap_lidar = ExecuteProcess(
        cmd=[
            'bash', '-c',
            'source /opt/ros/humble/setup.bash && '
            'source /home/user/ws/install/setup.bash && '
            'python3 /home/user/ws/src/oak_bringup/oak_bringup/lidar_relay.py'
        ],
        output='screen'
    )

    return LaunchDescription([
        depthai_launch,
        static_tf,
        remap_lidar,
    ])
