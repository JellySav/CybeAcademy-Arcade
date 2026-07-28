import pygame
import math

class NetworkNode:
    """
    Clase base para representar nodos interconectados dentro de una red
    (Servidores, Routers, Dispositivos IoT o Neuronas).
    """
    def __init__(self, node_id, name, x, y, radius=30, color=(60, 150, 255)):
        self.node_id = node_id
        self.name = name
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.status = "SECURE"
        self.health = 100
        self.connections = []

    def connect_to(self, other_node):
        """Crea una conexión bidireccional con otro nodo."""
        if other_node not in self.connections:
            self.connections.append(other_node)
            other_node.connections.append(self)

    def draw_connections(self, screen, line_color=(40, 60, 90), width=2):
        """Dibuja las líneas de conexión hacia otros nodos."""
        for target in self.connections:
            # Solo dibujamos una vez por par para evitar duplicar renderizado
            if target.node_id > self.node_id:
                pygame.draw.line(screen, line_color, (self.x, self.y), (target.x, target.y), width)

    def draw(self, screen, font, active_border=False, border_color=(0, 255, 180)):
        """Renders del nodo, su borde y su etiqueta."""
        # Halo / Borde de estado activo (por ejemplo, Firewall)
        if active_border:
            pygame.draw.circle(screen, border_color, (self.x, self.y), self.radius + 8, 3)

        # Cuerpo principal del nodo
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

        # Etiqueta de texto
        label = font.render(f"[{self.node_id}] {self.name}", True, (220, 230, 240))
        label_rect = label.get_rect(center=(self.x, self.y + self.radius + 15))
        screen.blit(label, label_rect)

    def is_clicked(self, pos):
        """Detecta si el usuario hizo clic sobre el nodo."""
        dist = math.hypot(pos[0] - self.x, pos[1] - self.y)
        return dist <= self.radius