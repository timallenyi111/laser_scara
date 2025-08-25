import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Header
import math
import time


class JointStatePublisher(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')
        self.publisher_ = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(0.1, self.publish_joint_states)  # 10 Hz
        self.p1 = 0
        self.p2 = 0
        self.start_time = time.time()

    def publish_joint_states(self):
        msg = JointState()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()

        # Define joint names
        msg.name = ['revolute_1', 'revolute_2']

        #increase joint position by 0.1 deg
        self.p1 += 0.0017
        self.p2 += 0.0017
        t = time.time() - self.start_time
        msg.position = [self.p1, self.p2]
        msg.velocity = []
        msg.effort = []

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = JointStatePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == 'main':
    main()
