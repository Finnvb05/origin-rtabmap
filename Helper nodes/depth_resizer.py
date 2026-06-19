import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
import cv2
import numpy as np
from cv_bridge import CvBridge

# ROS2 node that resizes depth images and adjusts camera info accordingly.
# Used in RTAB-map launch file for the RealSense D435f.

class DepthResizer(Node):
    def __init__(self):
        super().__init__('depth_resizer')
        self.bridge = CvBridge()
        self.target_width = 640
        self.target_height = 480

        self.image_sub = self.create_subscription(
            Image,
            '/robot/camera/depth/image_rect_raw',
            self.image_callback,
            10
        )
        self.info_sub = self.create_subscription(
            CameraInfo,
            '/robot/camera/depth/camera_info',
            self.info_callback,
            10
        )
        self.color_info_sub = self.create_subscription(
            CameraInfo,
            '/robot/camera/color/camera_info',
            self.color_info_callback,
            10
        )
        self.image_pub = self.create_publisher(
            Image,
            '/robot/camera/depth/image_resized',
            10
        )
        self.info_pub = self.create_publisher(
            CameraInfo,
            '/robot/camera/depth/camera_info_resized',
            10
        )
        self.color_info_pub = self.create_publisher(
            CameraInfo,
            '/robot/camera/color/camera_info_corrected',
            10
        )
        self.get_logger().info('Depth resizer started: 848x480 -> 640x480')

    def image_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='passthrough')
        resized = cv2.resize(
            cv_image,
            (self.target_width, self.target_height),
            interpolation=cv2.INTER_NEAREST
        )
        out_msg = self.bridge.cv2_to_imgmsg(resized, encoding=msg.encoding)
        out_msg.header = msg.header
        self.image_pub.publish(out_msg)

    def info_callback(self, msg):
        scale_x = self.target_width / msg.width
        scale_y = self.target_height / msg.height
        msg.width = self.target_width
        msg.height = self.target_height
        k = list(msg.k)
        k[0] *= scale_x
        k[2] *= scale_x
        k[4] *= scale_y
        k[5] *= scale_y
        msg.k = k
        p = list(msg.p)
        p[0] *= scale_x
        p[2] *= scale_x
        p[5] *= scale_y
        p[6] *= scale_y
        msg.p = p
        self.info_pub.publish(msg)

    def color_info_callback(self, msg):
        msg.width = 640
        msg.height = 480
        self.color_info_pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DepthResizer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
