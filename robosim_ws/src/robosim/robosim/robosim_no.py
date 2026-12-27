import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist

class robosim_no(Node):
    def __init__(self):
        super().__init__("robosim")
        self.parou = False
        self.distancia_parede = self.declare_parameter("distancia_parede", 3.0).value
        self.dt = 0.1
        self.x = 0.0
        self.v = 0.0

        self.pub = self.create_publisher(Float32, "distancia", 10)
        self.create_subscription(Twist, "cmd_vel", self.recebeMsg, 10)
        self.create_timer(self.dt, self.passo)

    def recebeMsg(self, msg):
        self.v = msg.linear.x
        if msg.linear.x == 0.0 and not self.parou:
            self.get_logger().info(f"parou a {self.x:.2f}m do ponto inicial")
            self.parou = True

    def passo(self):
        self.x += self.v * self.dt
        if not self.parou:
            self.get_logger().info(f"andou {self.x:.2f}m do ponto inicial")
        
        distancia = Float32()
        distancia.data = self.distancia_parede - self.x
        self.pub.publish(distancia)

def main(args=None):
    rclpy.init(args=args)
    no = robosim_no()
    try:
        rclpy.spin(no)
    except KeyboardInterrupt:
        pass
    no.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()

if __name__ == "__main__":
    main()




