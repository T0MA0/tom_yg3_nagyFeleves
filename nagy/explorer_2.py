import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from rclpy.qos import ReliabilityPolicy, QoSProfile

class RobotPorszivo(Node):
    def __init__(self):
        super().__init__('robot_porszivo')
        
        # Kiadja a parancsokat a kerekeknek
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Figyeli a lézert (Best Effort módban, hogy biztosan működjön)
        self.subscriber = self.create_subscription(
            LaserScan, 
            '/scan', 
            self.laser_callback, 
            QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT))
            

    def laser_callback(self, msg):
        # Létrehozzuk a mozgási parancsot
        cmd = Twist()
        
        # A lézer 360 fokban lát. Minket csak az eleje érdekel.
        # A 0. index az eleje. Vesszük az első 30 és az utolsó 30 fokot (jobb és bal eleje).
        front_left = msg.ranges[0:30]
        front_right = msg.ranges[-30:]
        
        # Egyesítjük a két oldalt, hogy lássuk, mi van elöl
        front_view = front_left + front_right
        
        # Kiszűrjük a hibás (végtelen) adatokat, és megkeressük a legközelebbi tárgyat
        valid_distances = [d for d in front_view if not (d == float('inf') or d == 0.0)]
        
        if not valid_distances:
            # Ha nem lát semmit ami akadály lenne akkor 10 métert tippelünk
            min_distance = 10.0
        else:
            min_distance = min(valid_distances)
        
        BIZTONSAGI_TAVOLSAG = 0.5  # Fél méterrel a fal előtt áll meg

        if min_distance < BIZTONSAGI_TAVOLSAG:
            # AKADÁLY VAN! -> Fordulás
            cmd.linear.x = 0.0      # Megáll
            cmd.angular.z = 0.5     # Fordul balra (fél sebességgel)
            # print(f"Akadály {min_distance:.2f}m-re! Fordulok...")
        else:
            # TISZTA A PÁLYA -> Előre
            cmd.linear.x = 0.2      # Megy előre
            cmd.angular.z = 0.0     # Nem fordul
            # print("Megyek előre...")

        self.publisher_.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    robot_porszivo = RobotPorszivo()
    
    try:
        rclpy.spin(robot_porszivo)
    except KeyboardInterrupt:
        stop_cmd = Twist()
        robot_porszivo.publisher_.publish(stop_cmd)
        robot_porszivo.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
