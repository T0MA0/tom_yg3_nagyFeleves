import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from rclpy.qos import ReliabilityPolicy, QoSProfile
import random

# Állapotok definiálása
STATE_DRIVE = 0   # Megy előre
STATE_TURN = 1    # Épp fordul, mert falat látott

class ProPorszivo(Node):
    def __init__(self):
        super().__init__('pro_porszivo')
        
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.scan_sub = self.create_subscription(
            LaserScan, 
            '/scan', 
            self.laser_callback, 
            QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT))

        self.state = STATE_DRIVE
        self.turn_direction = 1 # 1 = Balra, -1 = Jobbra
        self.target_turn_duration = 0
        self.current_turn_counter = 0

        # KONFIGURÁCIÓ
        self.OBSTACLE_DIST = 0.45  # Milyen közel engedje a falat (méter)
        self.SPEED_LINEAR = 0.25   # Előre sebesség
        self.SPEED_ANGULAR = 0.8   # Forgási sebesség

    def laser_callback(self, msg):
        cmd = Twist()

        # 1. SZENZOR ADATOK FELDOLGOZÁSA
        # Csak az előre néző (pl. -30 és +30 fok közötti) sugarakat nézzük
        
        # Biztonsági szűrés: a robot saját testét (0.2m alatt) ne lássa
        ranges = [r for r in msg.ranges if r > 0.2] 
        
        if not ranges:
            return # Ha nincs érvényes adat, ne csináljon semmit

        front_sector = ranges[0:30] + ranges[-30:]
        min_front_dist = min(front_sector) if front_sector else 10.0

        # --- ÁLLAPOTGÉP ---

        if self.state == STATE_DRIVE:
            if min_front_dist < self.OBSTACLE_DIST:
                print(f"Akadály észlelve ({min_front_dist:.2f}m)! Fordulás...")
                self.state = STATE_TURN
                
                self.turn_direction = 1 if random.random() > 0.5 else -1
                
                self.target_turn_counter = random.randint(10, 30) 
                self.current_turn_counter = 0
                
            else:
                cmd.linear.x = self.SPEED_LINEAR
                cmd.angular.z = 0.0

        elif self.state == STATE_TURN:
            cmd.linear.x = 0.0
            cmd.angular.z = self.SPEED_ANGULAR * self.turn_direction
            
            self.current_turn_counter += 1

            if (self.current_turn_counter > self.target_turn_counter) and (min_front_dist > self.OBSTACLE_DIST * 1.2):
                print("Út tiszta, indulás előre!")
                self.state = STATE_DRIVE
                cmd.angular.z = 0.0

        self.publisher_.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = ProPorszivo()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.publisher_.publish(Twist()) # Biztonsági megállás
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
