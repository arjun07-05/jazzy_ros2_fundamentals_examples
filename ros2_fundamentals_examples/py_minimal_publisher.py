#! /usr/bin/env python3

"""
Description:
    This ROS 2 node periodically publishes "Hello World" messages to a topic.

------
Publishing Topics:
    The channel containing the "Hello world" messages
    /py_example_topic - std_msgs/String

Subscription Topics:
    Nonec
------
Author: arjun-bhojani
Date: September 3, 2025
"""
import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class MinimalPyPublisher(Node):
    """Create a minimal publisher node.
    """

    def __init__(self):
        """Create a custom node class for publishing messages
        """

        super().__init__('minimal_py_publisher')

        self.publishers_1 = self.create_publisher(String, '/py_example_topic', 10)

        time_period = 0.5
        self.timer = self.create_timer(time_period, self.timer_callback)

        self.i = 0

    def timer_callback(self):
        """Callback function executed periodically by the timer
        """

        msg = String()

        msg.data = 'Hello World: %d' % self.i

        self.publishers_1.publish(msg)

        self.get_logger().info('Publishing: %s' % msg.data)

        self.i = self.i + 1


def main(args=None):
    """Main function to start the ROS 2 node

    Args:
        args (List, optional): Command-line arguments. Default to none.
    """

    rclpy.init(args=args)

    minimal_py_publisher = MinimalPyPublisher()

    rclpy.spin(minimal_py_publisher)

    minimal_py_publisher.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
