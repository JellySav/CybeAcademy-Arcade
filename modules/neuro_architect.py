import pygame
import math
import random

WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Cyber/Neón
COLOR_BG = (12, 14, 25)
COLOR_NODE = (0, 220, 255)
COLOR_TEXT = (220, 230, 240)
COLOR_WEIGHT_POS = (50, 255, 120)  # Verde si el peso es positivo
COLOR_WEIGHT_NEG = (255, 70, 90)   # Rojo si el peso es negativo

def sigmoid(x):
    """Función de activación Sigmoide: comprime cualquier valor entre 0 y 1."""
    return 1 / (1 + math.exp(-max(-500, min(500, x)))) # Evita overflow

class NeuroArchitectGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.game_over = False

        # --- Parámetros de la Red Neuronal (1 Neurona / Perceptrón) ---
        # Entradas: [Distancia al obstáculo (normalizada 0-1), Velocidad (0-1)]
        self.w1 = 1.5   # Peso para la Entrada 1 (Distancia)
        self.w2 = -2.0  # Peso para la Entrada 2 (Velocidad)
        self.bias = 0.5 # Sesgo (Bias)

        # --- Estado del Juego ---
        self.player_y = HEIGHT - 100
        self.is_jumping = False
        self.jump_speed = -12
        self.gravity = 0.8
        self.vy = 0

        self.obstacle_x = WIDTH + 100
        self.obstacle_speed = 6
        self.score = 0

    def forward_pass(self, dist_norm, speed_norm):
        """Propagación hacia adelante: calculamos la salida de la neurona."""
        # Z = (x1 * w1) + (x2 * w2) + bias
        z = (dist_norm * self.w1) + (speed_norm * self.w2) + self.bias
        output = sigmoid(z) # Salida entre 0 y 1
        return output

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                # Modificar Pesos y Sesgo con Teclado
                if event.key == pygame.K_q: self.w1 += 0.25
                if event.key == pygame.K_a: self.w1 -= 0.25
                if event.key == pygame.K_w: self.w2 += 0.25
                if event.key == pygame.K_s: self.w2 -= 0.25
                if event.key == pygame.K_e: self.bias += 0.25
                if event.key == pygame.K_d: self.bias -= 0.25

                if event.key == pygame.K_r and self.game_over:
                    self.__init__(self.screen, self.clock)

        return None

    def update(self):
        if self.game_over:
            return

        # 1. Mover Obstáculo
        self.obstacle_x -= self.obstacle_speed
        if self.obstacle_x < -30:
            self.obstacle_x = WIDTH + random.randint(50, 150)
            self.obstacle_speed = random.randint(5, 9)
            self.score += 1

        # 2. Preparar Entradas Normalizadas (Valores entre 0.0 y 1.0)
        dist_raw = max(0, self.obstacle_x - 150)
        dist_norm = dist_raw / WIDTH
        speed_norm = self.obstacle_speed / 10.0

        # 3. Predicción de la Red Neuronal
        activation = self.forward_pass(dist_norm, speed_norm)

        # Si la neurona se activa (> 0.5), el bot toma la decisión de SALTAR
        if activation > 0.5 and not self.is_jumping:
            self.is_jumping = True
            self.vy = self.jump_speed

        # 4. Física del Salto del Jugador/Bot
        if self.is_jumping:
            self.player_y += self.vy
            self.vy += self.gravity
            if self.player_y >= HEIGHT - 100:
                self.player_y = HEIGHT - 100
                self.is_jumping = False

        # 5. Colisión con Obstáculo
        player_rect = pygame.Rect(150, self.player_y, 40, 40)
        obstacle_rect = pygame.Rect(self.obstacle_x, HEIGHT - 90, 30, 30)

        if player_rect.colliderect(obstacle_rect):
            self.game_over = True

    def draw(self):
        self.screen.fill(COLOR_BG)

        # --- A. DIBUJAR EL ESCENARIO DEL JUEGO ---
        pygame.draw.line(self.screen, (60, 70, 90), (0, HEIGHT - 60), (WIDTH, HEIGHT - 60), 3) # Suelo
        pygame.draw.rect(self.screen, (0, 255, 200), (150, self.player_y, 40, 40)) # Personaje Bot
        pygame.draw.rect(self.screen, (255, 60, 90), (self.obstacle_x, HEIGHT - 90, 30, 30)) # Obstáculo

        # --- B. VISUALIZACIÓN DE LA RED NEURONAL ---
        # Posiciones de los nodos
        in1_pos = (100, 120)  # Entrada 1: Distancia
        in2_pos = (100, 220)  # Entrada 2: Velocidad
        out_pos = (350, 170)  # Neurona de Salida (Salto)

        # Dibujar Sinapsis / Conexiones (Grosor proporcional al peso)
        color_w1 = COLOR_WEIGHT_POS if self.w1 >= 0 else COLOR_WEIGHT_NEG
        color_w2 = COLOR_WEIGHT_POS if self.w2 >= 0 else COLOR_WEIGHT_NEG
        
        pygame.draw.line(self.screen, color_w1, in1_pos, out_pos, int(max(1, abs(self.w1) * 2)))
        pygame.draw.line(self.screen, color_w2, in2_pos, out_pos, int(max(1, abs(self.w2) * 2)))

        # Dibujar Nodos
        pygame.draw.circle(self.screen, COLOR_NODE, in1_pos, 25)
        pygame.draw.circle(self.screen, COLOR_NODE, in2_pos, 25)
        pygame.draw.circle(self.screen, (255, 200, 0), out_pos, 30)

        # Calcular valor actual para mostrar en pantalla
        dist_norm = max(0, self.obstacle_x - 150) / WIDTH
        speed_norm = self.obstacle_speed / 10.0
        activation = self.forward_pass(dist_norm, speed_norm)

        # Textos de los Nodos
        font_sm = pygame.font.SysFont("arial", 12, bold=True)
        font_md = pygame.font.SysFont("arial", 16)

        # Entradas
        t1 = font_sm.render(f"Dist: {dist_norm:.2f}", True, (10, 10, 20))
        t2 = font_sm.render(f"Vel: {speed_norm:.2f}", True, (10, 10, 20))
        self.screen.blit(t1, (in1_pos[0] - 20, in1_pos[1] - 5))
        self.screen.blit(t2, (in2_pos[0] - 20, in2_pos[1] - 5))

        # Salida (Activación Sigmoide)
        tout = font_sm.render(f"A: {activation:.2f}", True, (10, 10, 20))
        self.screen.blit(tout, (out_pos[0] - 18, out_pos[1] - 5))

        # --- C. PANEL DE CONTROLES DE LA MATEMÁTICA ---
        panel_x = 450
        txt_w1 = font_md.render(f"[Q/A] Peso Distancia (W1): {self.w1:.2f}", True, COLOR_TEXT)
        txt_w2 = font_md.render(f"[W/S] Peso Velocidad (W2): {self.w2:.2f}", True, COLOR_TEXT)
        txt_b = font_md.render(f"[E/D] Sesgo (Bias): {self.bias:.2f}", True, COLOR_TEXT)
        
        formula_txt = font_md.render(f"Fórmula: σ( (Dist * {self.w1:.2f}) + (Vel * {self.w2:.2f}) + {self.bias:.2f} )", True, (0, 255, 180))

        self.screen.blit(txt_w1, (panel_x, 80))
        self.screen.blit(txt_w2, (panel_x, 110))
        self.screen.blit(txt_b, (panel_x, 140))
        self.screen.blit(formula_txt, (panel_x, 180))

        # Título y Puntaje
        title_font = pygame.font.SysFont("arial", 22, bold=True)
        title = title_font.render("🧠 NEURO ARCHITECT: Entrena el Perceptrón", True, COLOR_TEXT)
        self.screen.blit(title, (20, 20))

        score_txt = title_font.render(f"Obstáculos Esquivados: {self.score}", True, COLOR_NODE)
        self.screen.blit(score_txt, (WIDTH - score_txt.get_width() - 20, 20))

        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(160)
            overlay.fill((0, 0, 0))
            self.screen.blit(overlay, (0, 0))

            go_txt = title_font.render("¡EL PERCEPTRÓN FALLÓ!", True, (255, 60, 90))
            self.screen.blit(go_txt, (WIDTH // 2 - go_txt.get_width() // 2, HEIGHT // 2 - 20))
            sub_txt = font_md.render("Ajusta los pesos/sesgo y presiona 'R' para reintentar", True, COLOR_TEXT)
            self.screen.blit(sub_txt, (WIDTH // 2 - sub_txt.get_width() // 2, HEIGHT // 2 + 20))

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

def run_neuro_architect(screen, clock):
    game = NeuroArchitectGame(screen, clock)
    return game.run()