import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math
import time

class RobotMozgato(Node):
    def __init__(self):
        super().__init__('robot_mozgato_node')
        # Létrehozunk egy "adót" (publisher), ami a /joint_states csatornán beszél
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        # Beállítjuk, hogy 0.05 másodpercenként (20 Hz) fusson a frissítés
        self.timer = self.create_timer(0.05, self.timer_callback)
        self.start_time = time.time()
        self.get_logger().info('A robot mozgató program elindult!')

    def timer_callback(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        
        # FONTOS: Ennek meg kell egyeznie az URDF-ben lévő joint nevével!
        msg.name = ['base_to_head_joint']
        
        # Kiszámoljuk az új pozíciót az idő függvényében (szinusz hullám)
        # Ez -1.57 és +1.57 radián (kb -90 és +90 fok) között fogja mozgatni
        aktualis_ido = time.time() - self.start_time
        pozicio = 1.57 * math.sin(aktualis_ido)
        
        msg.position = [pozicio]
        
        # Elküldjük az üzenetet
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = RobotMozgato()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
