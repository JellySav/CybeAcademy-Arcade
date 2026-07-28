import pygame
import random

WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores
COLOR_BG = (15, 20, 30)
COLOR_RED_TEAM = (255, 60, 80)
COLOR_BLUE_TEAM = (60, 150, 255)
COLOR_TEXT = (220, 230, 240)
COLOR_FIREWALL = (0, 255, 180)

class RedVsBlueGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.running = True
        
        # Modo de Juego: 'BLUE' (Defensor) o 'RED' (Atacante)
        self.mode = "BLUE"
        
        # Infraestructura Simulada (Nodos de Red)
        self.nodes = [
            {"name": "Web Server", "pos": (200, 300), "status": "SECURE", "health": 100},
            {"name": "Database", "pos": (400, 200), "status": "SECURE", "health": 100},
            {"name": "User PC", "pos": (400, 400), "status": "SECURE", "health": 100},
            {"name": "Domain Controller", "pos": (600, 300), "status": "SECURE", "health": 100},
        ]
        
        # Defensas Activas (Blue Team)
        self.firewalls = [False, False, False, False]
        
        # Ataques en curso (Red Team)
        self.attacks = []
        self.spawn_timer = 0
        self.score = 0

    def spawn_attack(self):
        """Red Team lanza un vector de ataque hacia un nodo."""
        target_idx = random.randint(0, len(self.nodes) - 1)
        attack_types = ["PortScan", "SQLi", "Phishing", "DDoS"]
        attack_type = random.choice(attack_types)
        
        self.attacks.append({
            "target": target_idx,
            "type": attack_type,
            "progress": 0, # 0 a 100%
            "speed": random.uniform(0.5, 1.5)
        })

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                # Interacción Blue Team: Presionar números 1-4 para colocar/reparar Firewalls
                if self.mode == "BLUE":
                    if event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                        idx = event.key - pygame.K_1
                        self.firewalls[idx] = not self.firewalls[idx] # Activa/Desactiva Firewall

    def update(self):
        # Generar ataques periódicos del Red Team
        self.spawn_timer += 1
        if self.spawn_timer > 120: # Cada 2 segundos
            self.spawn_attack()
            self.spawn_timer = 0

        # Procesar ataques en progreso
        for attack in self.attacks[:]:
            target_idx = attack["target"]
            node = self.nodes[target_idx]
            
            # Si el Blue Team tiene un Firewall activo en ese nodo, el ataque se bloquea más fácil
            damage_multiplier = 0.2 if self.firewalls[target_idx] else 1.0
            attack["progress"] += attack["speed"] * damage_multiplier

            # Si el ataque llega al 100%, vulnera el nodo
            if attack["progress"] >= 100:
                node["health"] -= 25
                if node["health"] <= 0:
                    node["status"] = "COMPROMISED"
                else:
                    node["status"] = "WARNING"
                self.attacks.remove(attack)
            elif self.firewalls[target_idx] and attack["progress"] > 50:
                # El firewall mitiga el ataque a mitad de camino
                self.attacks.remove(attack)
                self.score += 10

    def draw(self):
        self.screen.fill(COLOR_BG)

        # 1. Dibujar conexiones de red entre nodos
        connections = [(0, 1), (0, 2), (1, 3), (2, 3)]
        for start, end in connections:
            pygame.draw.line(self.screen, (40, 60, 90), self.nodes[start]["pos"], self.nodes[end]["pos"], 2)

        # 2. Dibujar Nodos de la Infraestructura
        font = pygame.font.SysFont("arial", 16)
        for i, node in enumerate(self.nodes):
            x, y = node["pos"]
            
            # Estado del nodo
            if node["status"] == "SECURE":
                color = COLOR_BLUE_TEAM
            elif node["status"] == "WARNING":
                color = (255, 180, 0)
            else:
                color = COLOR_RED_TEAM

            # Dibujar Nodo
            pygame.draw.circle(self.screen, color, (x, y), 30)
            
            # Dibujar Firewall si está activo
            if self.firewalls[i]:
                pygame.draw.circle(self.screen, COLOR_FIREWALL, (x, y), 38, 3)

            # Etiqueta
            txt = font.render(f"[{i+1}] {node['name']} ({node['health']}%)", True, COLOR_TEXT)
            self.screen.blit(txt, (x - txt.get_width() // 2, y + 40))

        # 3. Dibujar Ataques en Curso (Red Team)
        for attack in self.attacks:
            target_pos = self.nodes[attack["target"]]["pos"]
            # Dibujar indicador de ataque progresivo
            atk_txt = font.render(f"⚠️ {attack['type']}", True, COLOR_RED_TEAM)
            self.screen.blit(atk_txt, (target_pos[0] - 30, target_pos[1] - 50))

        # 4. Interfaz UI
        title_font = pygame.font.SysFont("arial", 22, bold=True)
        title = title_font.render("🛡️ CYBER SIM: Red Team vs Blue Team", True, COLOR_TEXT)
        self.screen.blit(title, (20, 20))

        info_font = pygame.font.SysFont("arial", 14)
        instructions = info_font.render("Modo Blue Team: Presiona teclas [1-4] para desplegar Firewalls / Parches en cada nodo", True, (160, 180, 200))
        self.screen.blit(instructions, (20, 55))

        score_txt = title_font.render(f"Ataques Mitigados: {self.score}", True, COLOR_FIREWALL)
        self.screen.blit(score_txt, (WIDTH - score_txt.get_width() - 20, 20))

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

def run_red_vs_blue(screen, clock):
    game = RedVsBlueGame(screen, clock)
    return game.run()