import pygame
import sys

# Importación de los módulos educativos
from modules.red_vs_blue import run_red_vs_blue
from modules.neuro_architect import run_neuro_architect
from modules.packet_route import run_packet_route
from modules.iot_grid_defend import run_iot_grid_defend

WIDTH, HEIGHT = 800, 600
FPS = 60

COLOR_BG = (10, 14, 23)
COLOR_TEXT = (200, 215, 230)
COLOR_SELECTED = (0, 255, 180)
COLOR_TITLE = (60, 160, 255)

class CyberArcadeLauncher:
    def __init__(self):
        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("🛡️ Cyber-Learning Arcade")
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 42, bold=True)
        self.option_font = pygame.font.SysFont("arial", 26)

        # Opciones del menú
        self.options = [
            ("🛡️ Red Vs Blue (Ciberseguridad)", self.start_red_vs_blue),
            ("🧠 NeuroArchitect (Redes Neuronales / IA)", self.start_neuro_architect),
            ("🌐 PacketRoute (Redes & Enrutamiento)", self.start_packet_route),
            ("📡 IoT GridDefend (Sistemas IoT & Botnets)", self.start_iot_grid_defend),
            ("❌ Salir", self.exit_app)
        ]
        self.selected_index = 0

    def start_red_vs_blue(self):
        return run_red_vs_blue(self.screen, self.clock)

    def start_neuro_architect(self):
        return run_neuro_architect(self.screen, self.clock)

    def start_packet_route(self):
        return run_packet_route(self.screen, self.clock)

    def start_iot_grid_defend(self):
        return run_iot_grid_defend(self.screen, self.clock)

    # Formato base para juegos en desarrollo por el momento -> 2
    def start_placeholder(self):
        print("Módulo en desarrollo...")
        return "MENU"

    def exit_app(self):
        return "EXIT"

    def draw(self):
        self.screen.fill(COLOR_BG)

        # Título
        title_text = self.title_font.render("CYBER LEARNING ARCADE", True, COLOR_TITLE)
        self.screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 60))

        sub_font = pygame.font.SysFont("arial", 16)
        sub_text = sub_font.render("Aprende Ciberseguridad, IA e Infraestructura Jugando", True, COLOR_TEXT)
        self.screen.blit(sub_text, (WIDTH // 2 - sub_text.get_width() // 2, 115))

        # Menú de Opciones
        start_y = 200
        spacing = 55

        for i, (label, _) in enumerate(self.options):
            if i == self.selected_index:
                color = COLOR_SELECTED
                display_text = f"> {label} <"
            else:
                color = COLOR_TEXT
                display_text = label

            surface = self.option_font.render(display_text, True, color)
            self.screen.blit(surface, (WIDTH // 2 - surface.get_width() // 2, start_y + i * spacing))

        pygame.display.flip()

    def run(self):
        in_menu = True
        while in_menu:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    in_menu = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        _, action = self.options[self.selected_index]
                        result = action()
                        if result == "EXIT":
                            in_menu = False

            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    launcher = CyberArcadeLauncher()
    launcher.run()