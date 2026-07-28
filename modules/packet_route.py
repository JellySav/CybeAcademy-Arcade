import pygame
import random
import math
from core.network_node import NetworkNode
from core.visual_terminal import VisualTerminal

WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Cyber / Networking -> Recordar en mayusculas
COLOR_BG = (10, 15, 25)
COLOR_TEXT = (220, 230, 240)
COLOR_ROUTER = (0, 180, 255)
COLOR_VLAN_10 = (255, 100, 100) # VLAN Finanzas
COLOR_VLAN_20 = (100, 255, 150) # VLAN I+D

class Packet:
    """Representa un paquete de datos IP navegando por la red."""
    def __init__(self, src_node, dest_node, vlan_id, ip_dest):
        self.current_pos = [float(src_node.x), float(src_node.y)]
        self.target_node = dest_node
        self.vlan_id = vlan_id
        self.ip_dest = ip_dest
        self.ttl = 64
        self.speed = 3.0
        self.arrived = False

    def update(self):
        """Mueve el paquete hacia el nodo objetivo actual."""
        dx = self.target_node.x - self.current_pos[0]
        dy = self.target_node.y - self.current_pos[1]
        dist = math.hypot(dx, dy)

        if dist < self.speed:
            self.current_pos = [float(self.target_node.x), float(self.target_node.y)]
            self.arrived = True
        else:
            self.current_pos[0] += (dx / dist) * self.speed
            self.current_pos[1] += (dy / dist) * self.speed

    def draw(self, screen):
        color = COLOR_VLAN_10 if self.vlan_id == 10 else COLOR_VLAN_20
        pos = (int(self.current_pos[0]), int(self.current_pos[1]))
        pygame.draw.circle(screen, color, pos, 7)
        pygame.draw.circle(screen, (255, 255, 255), pos, 8, 1)

class PacketRouteGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.score = 0
        self.dropped_packets = 0

        # Componente Terminal en la parte inferior
        self.terminal = VisualTerminal(20, 430, 760, 150)
        self.terminal.log("PacketRoute Engine Inicializado.", prefix="[NET]")
        self.terminal.log("Configura la interfaz del Router Central [1] para direccionar paquetes.", prefix="[CFG]")

        # --- Nodos de la Red ---
        # Router Central (R1)
        self.r1 = NetworkNode(1, "Core Router", 400, 200, radius=35, color=COLOR_ROUTER)

        # Destinos (Subredes/VLANs)
        self.dest_vlan10 = NetworkNode(2, "Subnet Finanzas (192.168.10.0/24)", 180, 80, radius=28, color=COLOR_VLAN_10)
        self.dest_vlan20 = NetworkNode(3, "Subnet I+D (10.0.20.0/24)", 620, 80, radius=28, color=COLOR_VLAN_20)
        self.src_gateway = NetworkNode(0, "Gateway Ingress", 400, 360, radius=25, color=(180, 180, 180))

        # Conectar nodos
        self.src_gateway.connect_to(self.r1)
        self.r1.connect_to(self.dest_vlan10)
        self.r1.connect_to(self.dest_vlan20)

        # Regla de Enrutamiento activa del Router Central: 10 -> Finanzas, 20 -> I+D
        # El jugador puede cambiar cuál VLAN envía hacia la izquierda o derecha
        self.r1_switch_mode = 10 # Significa que la interfaz izquierda atiende VLAN 10

        self.packets = []
        self.spawn_timer = 0

    def spawn_packet(self):
        """Genera un paquete aleatorio en el Gateway de Entrada."""
        vlan = random.choice([10, 20])
        ip = f"192.168.10.{random.randint(2, 254)}" if vlan == 10 else f"10.0.20.{random.randint(2, 254)}"
        pkt = Packet(self.src_gateway, self.r1, vlan, ip)
        self.packets.append(pkt)
        self.terminal.log(f"Ingreso Paquete: IP={ip} | VLAN Tag={vlan}", prefix="[IN]")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

                # CAMBIAR REGLA DE ENRUTAMIENTO EN EL ROUTER CENTRAL
                if event.key == pygame.K_SPACE:
                    self.r1_switch_mode = 20 if self.r1_switch_mode == 10 else 10
                    self.terminal.log(f"R1 Switch Mode cambiado a: VLAN {self.r1_switch_mode} -> Izquierda", prefix="[SW]")

        return None

    def update(self):
        # Spawning periódico
        self.spawn_timer += 1
        if self.spawn_timer > 90: # Cada 1.5 segundos
            self.spawn_packet()
            self.spawn_timer = 0

        # Actualizar paquetes
        for pkt in self.packets[:]:
            pkt.update()

            if pkt.arrived:
                # Si llegó al Router Central, aplicar la tabla/regla de enrutamiento
                if pkt.target_node == self.r1:
                    pkt.ttl -= 1
                    # Regla de reenvío: si coincide la VLAN activa con el filtro del puerto
                    if pkt.vlan_id == self.r1_switch_mode:
                        pkt.target_node = self.dest_vlan10
                    else:
                        pkt.target_node = self.dest_vlan20
                    pkt.arrived = False

                # Si llegó a una subred de destino final
                elif pkt.target_node in [self.dest_vlan10, self.dest_vlan20]:
                    correct_vlan10 = (pkt.target_node == self.dest_vlan10 and pkt.vlan_id == 10)
                    correct_vlan20 = (pkt.target_node == self.dest_vlan20 and pkt.vlan_id == 20)

                    if correct_vlan10 or correct_vlan20:
                        self.score += 15
                        self.terminal.log(f"SUCCESS: Paquete {pkt.ip_dest} entregado correctamente.", prefix="[OK]")
                    else:
                        self.dropped_packets += 1
                        self.terminal.log(f"ERROR: Paquete VLAN {pkt.vlan_id} entregado en Subnet incorrecta!", prefix="[DROP]")

                    self.packets.remove(pkt)

    def draw(self):
        self.screen.fill(COLOR_BG)

        # 1. Dibujar conexiones entre nodos de red
        self.r1.draw_connections(self.screen)
        self.src_gateway.draw_connections(self.screen)

        # 2. Dibujar Nodos
        font_sm = pygame.font.SysFont("arial", 13)
        self.r1.draw(self.screen, font_sm, active_border=True, border_color=(0, 255, 200))
        self.dest_vlan10.draw(self.screen, font_sm)
        self.dest_vlan20.draw(self.screen, font_sm)
        self.src_gateway.draw(self.screen, font_sm)

        # Indicador visual del switch de la VLAN en R1
        font_mode = pygame.font.SysFont("arial", 14, bold=True)
        sw_txt = font_mode.render(f"Filtro Izq: VLAN {self.r1_switch_mode}", True, (255, 255, 0))
        self.screen.blit(sw_txt, (self.r1.x - sw_txt.get_width() // 2, self.r1.y - 55))

        # 3. Dibujar Paquetes
        for pkt in self.packets:
            pkt.draw(self.screen)

        # 4. Dibujar Terminal de Logs
        self.terminal.draw(self.screen)

        # 5. UI Superior
        title_font = pygame.font.SysFont("arial", 22, bold=True)
        title = title_font.render("🌐 PACKET ROUTE: Enrutamiento IP & VLANs", True, COLOR_TEXT)
        self.screen.blit(title, (20, 15))

        info_font = pygame.font.SysFont("arial", 14)
        info = info_font.render("Presiona [ESPACIO] para cambiar la regla de la interfaz en R1", True, (160, 180, 200))
        self.screen.blit(info, (20, 42))

        score_txt = title_font.render(f"Score: {self.score} | Drops: {self.dropped_packets}", True, (0, 255, 180))
        self.screen.blit(score_txt, (WIDTH - score_txt.get_width() - 20, 15))

        pygame.display.flip()

    def run(self):
        while self.running:
            action = self.handle_events()
            if action == "EXIT":
                return "EXIT"
            self.update()
            self.draw()
            self.clock.tick(FPS)
        return "MENU"

def run_packet_route(screen, clock):
    game = PacketRouteGame(screen, clock)
    return game.run()