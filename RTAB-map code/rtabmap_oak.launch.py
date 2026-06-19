from launch import LaunchDescription
from launch_ros.actions import Node

# RTAB map launch file for the OAK4D.
# Requires the oak_remap.launch.py to be running if used for during live mapping.

def generate_launch_description():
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
            'database_path': '/home/user/rtabmap.db',
            'qos_image': 1,
            'qos_camera_info': 1,
            'qos_odom': 1,
            'qos_scan_cloud': 2,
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
            ('rgb/image', '/oak/rgb/image_raw'),
            ('rgb/camera_info', '/oak/rgb/camera_info'),
            ('depth/image', '/oak/stereo/image_raw'),
            ('depth/camera_info', '/oak/stereo/camera_info'),
            ('scan_cloud', '/oak/lidar/points'),
            ('odom', '/robot/odom'),
        ]
    )
    return LaunchDescription([rtabmap_node])
