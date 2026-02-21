import pygame
import random
import sys

# --- INICIALIZACIÓN ---
pygame.init()
ANCHO, ALTO = 800, 400 # Formato panorámico tipo T-Rex
screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Health Run: Edición Minimalista")
reloj = pygame.time.Clock()

# --- PALETA DE COLORES T-REX (CHROME) ---
C_FONDO = (247, 247, 247)  # El gris casi blanco icónico
C_GRIS_OSCURO = (83, 83, 83) # El color del dinosaurio y obstáculos
C_BLANCO = (255, 255, 255)

# --- CONFIGURACIÓN DE TEXTOS ---
# Usamos fuentes del sistema que siempre funcionan
fuente_score = pygame.font.SysFont("monospace", 20, bold=True)
fuente_msg = pygame.font.SysFont("monospace", 18, bold=True)
fuente_grande = pygame.font.SysFont("monospace", 30, bold=True)

# --- DATOS DE ALIMENTOS ---
# (Nombre, Es_Saludable)
ALIMENTOS = [
    ("MANZANA", True), ("PERA", True), ("BRÓCOLI", True), 
    ("AGUA", True), ("TOMATE", True), ("AVENA", True),
    ("PIZZA", False), ("DONA", False), ("SODA", False), 
    ("DULCES", False), ("FRITURAS", False), ("BURGER", False)
]

class ObjetoCae:
    def __init__(self):
        self.nombre, self.es_sano = random.choice(ALIMENTOS)
        self.x = random.randint(100, ANCHO - 100)
        self.y = -20
        self.velocidad = random.randint(4, 6)
        # Crear la etiqueta de texto
        self.txt_surface = fuente_msg.render(self.nombre, True, C_GRIS_OSCURO)
        self.rect = self.txt_surface.get_rect(center=(self.x, self.y))

    def caer(self):
        self.y += self.velocidad
        self.rect.centery = self.y

    def dibujar(self):
        # Dibujar un recuadro simple alrededor de la palabra (estilo minimalista)
        pygame.draw.rect(screen, C_GRIS_OSCURO, self.rect.inflate(10, 10), 2)
        screen.blit(self.txt_surface, self.rect)

class Carrito:
    def __init__(self):
        self.rect = pygame.Rect(ANCHO//2 - 50, ALTO - 60, 100, 30)
        
    def mover(self):
        pos_x = pygame.mouse.get_pos()[0]
        self.rect.centerx = pos_x
        # Limites de pantalla
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > ANCHO: self.rect.right = ANCHO

    def dibujar(self):
        # Dibujo estilo T-Rex (pixelado/recto)
        pygame.draw.rect(screen, C_GRIS_OSCURO, self.rect)
        # "Ruedas" o base
        pygame.draw.rect(screen, C_GRIS_OSCURO, (self.rect.x + 10, self.rect.bottom, 15, 5))
        pygame.draw.rect(screen, C_GRIS_OSCURO, (self.rect.x + 75, self.rect.bottom, 15, 5))

# --- VARIABLES DE ESTADO ---
carrito = Carrito()
objetos = []
score = 0
vidas = 3
estado = "INICIO"

def centrar_texto(texto, y_offset, font=fuente_msg):
    # Función para que el texto nunca se salga y quede centrado
    img = font.render(texto, True, C_GRIS_OSCURO)
    rect = img.get_rect(center=(ANCHO//2, ALTO//2 + y_offset))
    screen.blit(img, rect)

# --- BUCLE PRINCIPAL ---
while True:
    screen.fill(C_FONDO)
    # Línea de suelo tipo Chrome
    pygame.draw.line(screen, C_GRIS_OSCURO, (0, ALTO-25), (ANCHO, ALTO-25), 2)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            if estado != "JUGANDO":
                objetos = []; score = 0; vidas = 3; estado = "JUGANDO"

    if estado == "JUGANDO":
        carrito.mover()
        carrito.dibujar()

        if random.random() < 0.02:
            objetos.append(ObjetoCae())

        for obj in objetos[:]:
            obj.caer()
            obj.dibujar()

            if carrito.rect.colliderect(obj.rect):
                if obj.es_sano:
                    score += 10
                else:
                    vidas -= 1
                objetos.remove(obj)
            elif obj.y > ALTO:
                objetos.remove(obj)

        if vidas <= 0: estado = "FIN"
        
        # UI
        txt_puntos = fuente_score.render(f"HI {score:05d}  V:{vidas}", True, C_GRIS_OSCURO)
        screen.blit(txt_puntos, (ANCHO - 200, 20))

    elif estado == "INICIO":
        centrar_texto("CAZADOR SALUDABLE", -40, fuente_grande)
        centrar_texto("Atrapa comida sana. Evita chatarra.", 10)
        centrar_texto("Haz CLICK para empezar", 50)

    elif estado == "FIN":
        centrar_texto("G A M E  O V E R", -40, fuente_grande)
        centrar_texto(f"PUNTOS LOGRADOS: {score}", 10)
        centrar_texto("Haz CLICK para reintentar", 50)

    pygame.display.flip()
    reloj.tick(60)