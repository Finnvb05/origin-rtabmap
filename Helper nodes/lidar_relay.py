import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
from sensor_msgs.msg import PointCloud2

# This node subscribes to the LiDAR point cloud topic with BEST_EFFORT QoS 
# and republishes it with RELIABLE QoS.

class LidarRelay(Node):
    def __init__(self):
        super().__init__('lidar_relay_qos')
        sub_qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )
        pub_qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )
        self.sub = self.create_subscription(
            PointCloud2, '/robot/lidar/points', self.callback, sub_qos)
        self.pub = self.create_publisher(
            PointCloud2, '/oak/lidar/points', pub_qos)
        self.get_logger().info('Lidar QoS relay started: BEST_EFFORT in -> RELIABLE out')

    def callback(self, msg):
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = LidarRelay()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
