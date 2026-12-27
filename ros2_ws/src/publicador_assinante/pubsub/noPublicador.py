import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class noPublicador(Node):
    def __init__(self):
        super().__init__("Publicador")
        self.publicador = self.create_publisher(String, "mensagens", 10)
        self.create_timer(1.0, self.temporizador)
        self.mensagem = String()
        self.mensagem.data = "começo"
        self.contador_ = 0
    
    def temporizador(self):
        self.publicador.publish(self.mensagem)
        self.get_logger().info(f"publicado a mensagem: {self.mensagem.data}")
        self.mensagem.data = str(self.contador_)
        self.contador_ += 1

def main(args=None):
    rclpy.init(args=args)
    no = noPublicador()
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
        

