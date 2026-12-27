import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32

class controlador(Node):
    def __init__(self):
        super().__init__("controlador")
        self.velocidade = self.declare_parameter("velocidade", 0.2).value
        self.distancia_de_parada = self.declare_parameter("distancia de parada", 0.5).value
        self.parou = False

        self.pub = self.create_publisher(Twist, "cmd_vel", 10)
        self.create_subscription(Float32, "distancia", self.recebeMsg, 10)

    def recebeMsg(self, msg):
        cmd = Twist()
        
        cmd.linear.x = self.velocidade if msg.data > self.distancia_de_parada else 0.0
        
        if cmd.linear.x == 0.0 and not self.parou:
            self.parou = True
            self.get_logger().info(f"parou em {msg.data:.2f}m da parede")

        self.pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    no = controlador()
    try:
        rclpy.spin(no)
    except KeyboardInterrupt:
        pass
    no.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()

if __name__ == "__main__":
    main()




