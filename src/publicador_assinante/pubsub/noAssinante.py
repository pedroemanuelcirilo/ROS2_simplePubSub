import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class noAssinante(Node):
    def __init__(self):
        super().__init__("Assinante")
        self.create_subscription(String, "mensagens", self.recebe_mensagem, 10)
        
    def recebe_mensagem(self, mensagem):
        self.get_logger().info(f"recebeu a mensagem: {mensagem.data}")

def main(args=None):
    rclpy.init(args=args)
    no = noAssinante()
    try:
        rclpy.spin(no)
    except KeyboardInterrupt:
        pass
    finally:
        no.destroy_node()                              
        
        if rclpy.ok():            
            rclpy.shutdown()

if __name__ == "__main__":
    main()
