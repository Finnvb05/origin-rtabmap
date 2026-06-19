from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess

# RTAB map launch file for the RealSense camera.
# Requires lidar_relay.py to be running for both live and bag mapping.

def generate_launch_description():
    depth_resizer = ExecuteProcess(
        cmd=[
            'bash', '-c',
            'source /opt/ros/humble/setup.bash && '
            'source /home/user/ws/install/setup.bash && '
            'python3 /home/user/ws/src/oak_bringup/oak_bringup/depth_resizer.py'
        ],
        output='screen'
    )

    rtabmap_node = Node(
        package='rtabmap_slam',
        executable='rtabmap',
        name='rtabmap',
        output='screen',
        parameters=[{
            'use_sim_time': True,
            'subscribe_depth': True,
            'subscribe_rgb': True,
            'subscribe_scan_cloud': True,
            'subscribe_odom': True,
            'frame_id': 'base_link',
            'odom_frame_id': 'odom',
            'map_frame_id': 'map',
            'publish_tf': False,
            'database_path': '/home/user/rtabmap_realsense.db',
            'qos_image': 1,
            'qos_camera_info': 1,
            'qos_odom': 1,
            'approx_sync': True,
            'sync_queue_size': 50,
            'topic_queue_size': 50,
            'Rtabmap/DetectionRate': '1.0',
            'Mem/IncrementalMemory': 'true',
            'Mem/InitWMWithAllNodes': 'false',
            'Mem/ImageKept': 'true',
            'Grid/Sensor': '1',
            'Kp/DetectorStrategy': '6',
            'RGBD/MarkerDetection': 'true',
            'Marker/Dictionary': '0',
            'Marker/OffsetId': '1',
            'Marker/Length': '0.2',
        }],
        remappings=[
            ('rgb/image', '/robot/camera/color/image_raw'),
            ('rgb/camera_info', '/robot/camera/color/camera_info_corrected'),
            ('depth/image', '/robot/camera/depth/image_resized'),
            ('depth/camera_info', '/robot/camera/depth/camera_info_resized'),
            ('scan_cloud', '/oak/lidar/points'),
            ('odom', '/robot/odom'),
        ]
    )

    return LaunchDescription([
        depth_resizer,
        rtabmap_node,
    ])
