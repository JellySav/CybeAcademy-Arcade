import pygame

class VisualTerminal:
    """
    Componente visual que emula una consola de comandos / log de eventos estilo hacker?? o tech
    """
    def __init__(self, x, y, width, height, bg_color=(10, 12, 18), text_color=(0, 255, 120)):
        self.rect = pygame.Rect(x, y, width, height)
        self.bg_color = bg_color
        self.text_color = text_color
        self.logs = []
        self.max_lines = (height - 10) // 18
        self.font = pygame.font.SysFont("monospace", 13)

    def log(self, message, prefix="[SYS]"):
        """Añade un nuevo mensaje al historial de la terminal."""
        formatted_msg = f"{prefix} {message}"
        self.logs.append(formatted_msg)
        if len(self.logs) > self.max_lines:
            self.logs.pop(0)

    def clear(self):
        """Limpia los logs."""
        self.logs.clear()

    def draw(self, screen):
        """Dibuja la terminal y sus líneas de código."""
        # Fondo de la terminal con borde fino
        pygame.draw.rect(screen, self.bg_color, self.rect)
        pygame.draw.rect(screen, (30, 45, 60), self.rect, 1)

        # Renderizar cada línea de texto
        y_offset = self.rect.y + 5
        for line in self.logs:
            txt_surface = self.font.render(line, True, self.text_color)
            screen.blit(txt_surface, (self.rect.x + 8, y_offset))
            y_offset += 18