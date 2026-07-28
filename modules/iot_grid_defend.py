import pygame
import random
import math
from core.network_node import NetworkNode
from core.visual_terminal import VisualTerminal

WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Cyber / IoT
COLOR_BG = (12, 16, 24)
COLOR_TEXT = (220, 230, 240)
COLOR_CORE_SERVER = (0, 180, 255)
COLOR_IOT_HEALTHY = (0, 255, 150)
COLOR_IOT_INFECTED = (255, 60, 60)
COLOR_IOT_PATCHED = (180, 100, 255)

class IoTDevice(NetworkNode):
    """Representa un nodo IoT con estado de vulnerabilidad y botnet."""
    def __init__(self, node_id, name, x, y):
        super().__init__(node_id, name, x, y, radius=22, color=COLOR_IOT_HEALTHY)
        self.state = "HEALTHY"  # HEALTHY, INFECTED, PATCHED, ISOLATED
        self.infection_timer = 0
        self.firmware_version = "v1.0"

    def infect(self):
        if self.state == "HEALTHY":
            self.state = "INFECTED"
            self.color = COLOR_IOT_INFECTED

    def patch(self):
        if self.state in ["HEALTHY", "INFECTED"]:
            self.state = "PATCHED"
            self.color = COLOR_IOT_PATCHED
            self.firmware_version = "v2.0 (Secured)"

    def isolate(self):
        self.state = "ISOLATED"
        self.color = (100, 100, 100)

class IoTGridDefendGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.score = 0
        self.grid_health = 100  # Salud de la infraestructura crítica (0-100%)

        # Componente Terminal de Logs
        self.terminal = VisualTerminal(20, 430, 760, 150)
        self.terminal.log("IoT GridDefend Engine Inicializado.", prefix="[GRID]")
        self.terminal.log("Haz Click Izq sobre un nodo para PARCHEAR | Click Der para AISLAR", prefix="[HELP]")

        # Servidor Central
        self.server = NetworkNode(0, "SCADA Central Server", 400, 100, radius=35, color=COLOR_CORE_SERVER)

        # Malla de Dispositivos IoT
        self.devices = []
        node_positions = [
            (150, 220, "Cam_Zone_A"),
            (300, 250, "Meter_Grid_1"),
            (500, 250, "Meter_Grid_2"),
            (650, 220, "Cam_Zone_B"),
            (220, 350, "Sensor_Temp_1"),
            (400, 360, "Gateway_Substation"),
            (580, 350, "Sensor_Temp_2")
        ]

        for idx, (x, y, name) in enumerate(node_positions, start=1):
            dev = IoTDevice(idx, name, x, y)
            dev.connect_to(self.server)
            self.devices.append(dev)

        # Infectar un dispositivo aleatorio al inicio (Paciente Cero)
        patient_zero = random.choice(self.devices)
        patient_zero.infect()
        self.terminal.log(f"¡ALERTA! Botnet detectada en nodo [{patient_zero.node_id}] {patient_zero.name}", prefix="[WARN]")

        self.botnet_tick = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for dev in self.devices:
                    if dev.is_clicked(pos):
                        # Click Izquierdo: Aplicar Parche de Seguridad
                        if event.button == 1:
                            if dev.state == "INFECTED":
                                dev.patch()
                                self.score += 20
                                self.terminal.log(f"Nodo [{dev.node_id}] parcheado y desinfectado.", prefix="[SEC]")
                            elif dev.state == "HEALTHY":
                                dev.patch()
                                self.score += 10
                                self.terminal.log(f"Nodo [{dev.node_id}] actualizado a Firmware v2.0.", prefix="[UPG]")

                        # Click Derecho: Poner en Cuarentena / Aislar
                        elif event.button == 3:
                            if dev.state != "ISOLATED":
                                dev.isolate()
                                self.terminal.log(f"Nodo [{dev.node_id}] aislado de la red.", prefix="[ISO]")

        return None

    def update(self):
        self.botnet_tick += 1

        # Lógica de Propagación Lateral de la Botnet (Cada 2 segundos)
        if self.botnet_tick > 120:
            self.botnet_tick = 0
            infected_nodes = [d for d in self.devices if d.state == "INFECTED"]

            for inf in infected_nodes:
                # Intentar infectar a un vecino sano
                susceptible = [d for d in self.devices if d.state == "HEALTHY"]
                if susceptible:
                    target = random.choice(susceptible)
                    target.infect()
                    self.terminal.log(f"Botnet se propagó de [{inf.node_id}] -> [{target.node_id}]", prefix="[ATTACK]")

                # Generar daño de DDoS al servidor central por cada nodo infectado
                self.grid_health = max(0, self.grid_health - 2)

            if self.grid_health <= 0:
                self.terminal.log("¡CRÍTICO! Servidor SCADA colapsado por DDoS. Game Over.", prefix="[FAIL]")

    def draw(self):
        self.screen.fill(COLOR_BG)

        # 1. Dibujar conexiones de red
        for dev in self.devices:
            if dev.state != "ISOLATED":
                # Si está infectado, mostrar la línea roja de ataque apuntando al servidor
                line_color = (255, 50, 50) if dev.state == "INFECTED" else (40, 70, 100)
                width = 3 if dev.state == "INFECTED" else 1
                pygame.draw.line(self.screen, line_color, (dev.x, dev.y), (self.server.x, self.server.y), width)

        # 2. Dibujar Servidor Central
        font_sm = pygame.font.SysFont("arial", 13)
        self.server.draw(self.screen, font_sm, active_border=True, border_color=COLOR_CORE_SERVER)

        # 3. Dibujar Dispositivos IoT
        for dev in self.devices:
            dev.draw(self.screen, font_sm, active_border=(dev.state == "INFECTED"), border_color=COLOR_IOT_INFECTED)

        # 4. Dibujar Terminal de Logs
        self.terminal.draw(self.screen)

        # 5. UI Superior
        title_font = pygame.font.SysFont("arial", 22, bold=True)
        title = title_font.render("📡 IoT GRIDDEFEND: Botnets & Infraestructura Crítica", True, COLOR_TEXT)
        self.screen.blit(title, (20, 15))

        # Barra de Salud de la Red (Grid Health)
        health_color = (0, 255, 150) if self.grid_health > 50 else (255, 150, 0) if self.grid_health > 20 else (255, 50, 50)
        pygame.draw.rect(self.screen, (40, 40, 50), (WIDTH - 220, 20, 200, 20))
        pygame.draw.rect(self.screen, health_color, (WIDTH - 220, 20, int(200 * (self.grid_health / 100)), 20))
        pygame.draw.rect(self.screen, (255, 255, 255), (WIDTH - 220, 20, 200, 20), 1)

        health_txt = font_sm.render(f"Grid Stability: {self.grid_health}%", True, (255, 255, 255))
        self.screen.blit(health_txt, (WIDTH - 210, 23))

        score_txt = font_sm.render(f"Puntaje: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_txt, (20, 45))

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

def run_iot_grid_defend(screen, clock):
    game = IoTGridDefendGame(screen, clock)
    return game.run()