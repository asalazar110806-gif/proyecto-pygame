import pygame
import sys
import random
import math
import asyncio  # Requerido para compatibilidad web con Pygbag

pygame.init()
pygame.mixer.init()

# Dimensiones de la pantalla
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("CodeQuest")

# --- PALETA DE COLORES CYBERPUNK / IDE NEON ---
BG_COLOR = (15, 15, 22)       
CARD_COLOR = (28, 28, 40)      
TEXT_COLOR = (240, 240, 245)    
ACCENT_COLOR = (0, 233, 255)  
SUCCESS_COLOR = (57, 255, 20)  
ERROR_COLOR = (255, 7, 58)    
GOLD_COLOR = (255, 211, 0)      
MENTOR_COLOR = (188, 19, 254)   
CODE_BG_COLOR = (10, 10, 14)

# Variables globales
FONT_TEXT = None
FONT_BTN = None
FONT_TITLE = None
FONT_SUBTITLE = None 
FONT_BUBBLE = None
FONT_CODE = None 

SONIDO_CORRECTO = None
SONIDO_INCORRECTO = None

PARTICULAS_FONDO = []

def inicializar_recursos():
    global FONT_TEXT, FONT_BTN, FONT_TITLE, FONT_SUBTITLE, FONT_BUBBLE, FONT_CODE
    global SONIDO_CORRECTO, SONIDO_INCORRECTO, PARTICULAS_FONDO
    
    # Fuentes
    FONT_TEXT = pygame.font.SysFont("monospace", 18, bold=True)
    FONT_BTN = pygame.font.SysFont("monospace", 15, bold=True) 
    FONT_TITLE = pygame.font.SysFont("Impact", 46)
    FONT_SUBTITLE = pygame.font.SysFont("monospace", 22, bold=True)
    FONT_BUBBLE = pygame.font.SysFont("monospace", 14, italic=True)
    FONT_CODE = pygame.font.SysFont("Consolas", 16, bold=True) 

    for _ in range(40):
        PARTICULAS_FONDO.append({
            "x": random.randint(0, SCREEN_WIDTH),
            "y": random.randint(0, SCREEN_HEIGHT),
            "velocidad": random.uniform(0.5, 2.0),
            "tamano": random.randint(2, 4),
            "color": random.choice([ACCENT_COLOR, MENTOR_COLOR, (40, 40, 60)])
        })

    try:
        SONIDO_CORRECTO = pygame.mixer.Sound("Efecto de acierto.mp3")
        SONIDO_INCORRECTO = pygame.mixer.Sound("Efecto de error.mp3")
    except Exception as e:
        print(f"Modo silencioso activo: {e}")

    try:
        pygame.mixer.music.load("Tema de fondo.mp3")
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f"Error musica: {e}")

# Banco de Preguntas
PREGUNTAS_POR_LENGUAJE = {
    "C++": {
        "Principiante": [
            {
                "tipo": "teorica",
                "pregunta": "¿Como se muestra un mensaje en la consola en C++ de forma estándar?",
                "opciones": ["print('Hola');", "std::cout << 'Hola';", "System.out.println('Hola');", "printf('Hola');"],
                "correcta": 1,
                "pista": "Usamos el flujo de salida 'cout' que pertenece al espacio de nombres estándar (std)."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para incluir la librería estándar de entrada y salida:",
                "codigo": "#include <_______>\n\nint main() {\n    std::cout << \"Hola\";\n    return 0;\n}",
                "opciones": ["stdio.h", "iostream", "conio.h", "string"],
                "correcta": 1,
                "pista": "Significa 'Input-Output Stream'."
            }
        ],
        "Avanzado": [
            {
                "tipo": "completar",
                "pregunta": "Completa la plantilla (Template) genérica para que reciba cualquier tipo T:",
                "codigo": "_______ \nT obtenerMax(T a, T b) {\n    return (a > b) ? a : b;\n}",
                "opciones": ["class", "generic", "template", "void"],
                "correcta": 2,
                "pista": "Es la palabra clave nativa de C++ para habilitar programación genérica."
            }
        ]
    },
    "Python": {
        "Principiante": [
            {
                "tipo": "teorica",
                "pregunta": "¿Cómo se muestra un texto en la consola usando Python?",
                "opciones": ["echo 'Hola'", "print('Hola')", "console.log('Hola')", "System.out.print('Hola')"],
                "correcta": 1,
                "pista": "Es una función integrada muy simple que empieza por 'p'."
            }
        ],
        "Avanzado": [
            {
                "tipo": "completar",
                "pregunta": "Completa el generador para que devuelva valores pausando su estado de ejecución:",
                "codigo": "def contador():\n    for i in range(10):\n        _______ i",
                "opciones": ["return", "yield", "produce", "break"],
                "correcta": 1,
                "pista": "Esta palabra pausa la función y conserva el contexto."
            }
        ]
    },
    "Java": {
        "Principiante": [
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es la instrucción básica para imprimir un texto en la consola en Java?",
                "opciones": ["print('Hola');", "Console.write('Hola');", "System.out.println('Hola');", "std::cout << 'Hola';"],
                "correcta": 2,
                "pista": "Es una ruta larga que pasa por el sistema, la salida estándar y llama a imprimir una línea."
            }
        ],
        "Avanzado": [
            {
                "tipo": "completar",
                "pregunta": "Completa la expresión Lambda usando el API de Streams para filtrar los números pares:",
                "codigo": "List pares = numeros.stream()\n    .filter(n -> n % 2 _______ 0)\n    .collect(Collectors.toList());",
                "opciones": ["=", "==", "equals", "is"],
                "correcta": 1,
                "pista": "Operador relacional de igualdad de primitivos en Java."
            }
        ]
    }
}

class Boton:
    def __init__(self, x, y, ancho, alto, texto, color_base, color_hover, neon_color=ACCENT_COLOR):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.texto = texto
        self.color_base = color_base
        self.color_hover = color_hover
        self.color_actual = color_base
        self.neon_color = neon_color
        self.is_hovered = False

    def dibujar(self, superficie):
        dibujar_rect = self.rect.copy()
        if self.is_hovered:
            dibujar_rect.inflate_ip(4, 4)
            for i in range(3, 0, -1):
                pygame.draw.rect(superficie, self.neon_color, dibujar_rect.inflate(i*2, i*2), width=1, border_radius=8)

        pygame.draw.rect(superficie, self.color_actual, dibujar_rect, border_radius=8)
        pygame.draw.rect(superficie, self.neon_color if self.is_hovered else (100, 100, 130), dibujar_rect, width=2, border_radius=8)
        
        palabras = self.texto.split(' ')
        lineas = []
        linea_actual = ""
        ancho_maximo_texto = dibujar_rect.width - 20 
        
        for palabra in palabras:
            test_linea = linea_actual + (" " if linea_actual else "") + palabra
            ancho_test, _ = FONT_BTN.size(test_linea)
            if ancho_test <= ancho_maximo_texto:
                linea_actual = test_linea
            else:
                if linea_actual: lineas.append(linea_actual)
                linea_actual = palabra
        if linea_actual: lineas.append(linea_actual)
            
        altura_fuente = FONT_BTN.get_linesize()
        altura_total_texto = len(lineas) * altura_fuente
        y_inicio = dibujar_rect.y + (dibujar_rect.height - altura_total_texto) // 2
        
        for i, linea in enumerate(lineas):
            txt_color = (255, 255, 255) if self.is_hovered else TEXT_COLOR
            txt_surface = FONT_BTN.render(linea, True, txt_color)
            x_linea = dibujar_rect.x + (dibujar_rect.width - txt_surface.get_width()) // 2
            y_linea = y_inicio + (i * altura_fuente)
            superficie.blit(txt_surface, (x_linea, y_linea))

    def verificar_hover(self, pos_mouse):
        if self.rect.collidepoint(pos_mouse):
            self.color_actual = self.color_hover
            self.is_hovered = True
            return True
        else:
            self.color_actual = self.color_base
            self.is_hovered = False
            return False

class Juego:
    def __init__(self):
        self.lenguaje_seleccionado = None
        self.dificultad_seleccionada = None
        self.estado = "INICIO"  
        self.botones_menu = []
        self.botones_dificultad = []
        self.botones_opciones = []
        self.respuestas_correctas = 0
        self.errores_cometidos = 0
        
        self.btn_iniciar_juego = Boton(SCREEN_WIDTH // 2 - 120, 480, 240, 60, "ENTRAR AL SISTEMA", ACCENT_COLOR, (0, 180, 210), ACCENT_COLOR)
        self.btn_repetir = Boton(SCREEN_WIDTH // 2 - 220, 475, 200, 55, "REINTENTAR", CARD_COLOR, (40, 40, 55), SUCCESS_COLOR)
        self.btn_menu_principal = Boton(SCREEN_WIDTH // 2 + 20, 475, 200, 55, "TERMINAL ENTORNO", CARD_COLOR, (40, 40, 55), ACCENT_COLOR)
        self.btn_volver = Boton(830, 20, 110, 40, "< BACK", CARD_COLOR, (40, 40, 55), ERROR_COLOR)
        
        self.mentor_mensaje = "¡Sistemas en línea! Elige un entorno de desarrollo para comenzar la depuración estática."
        self.mentor_emocion = "normal"  
        
        self.crear_botones_menu()
        self.crear_botones_dificultad()

    def dibujar_fondo_cyber(self, superficie):
        superficie.fill(BG_COLOR)
        for x in range(0, SCREEN_WIDTH, 40):
            pygame.draw.line(superficie, (25, 25, 35), (x, 0), (x, SCREEN_HEIGHT), 1)
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(superficie, (25, 25, 35), (0, y), (SCREEN_WIDTH, y), 1)
            
        for p in PARTICULAS_FONDO:
            p["y"] += p["velocidad"]
            if p["y"] > SCREEN_HEIGHT:
                p["y"] = 0
                p["x"] = random.randint(0, SCREEN_WIDTH)
            pygame.draw.circle(superficie, p["color"], (int(p["x"]), int(p["y"])), p["tamano"])

    def dibujar_bug_procedural(self, superficie, x, y):
        tiempo = pygame.time.get_ticks()
        oscilacion = math.sin(tiempo * 0.007) * 5
        oscilacion_patas = math.sin(tiempo * 0.015) * 4

        color_patas = (100, 100, 120)
        pygame.draw.line(superficie, color_patas, (x + 20, y + 35), (x - 5, y + 25 + oscilacion_patas), 4)
        pygame.draw.line(superficie, color_patas, (x + 20, y + 50), (x - 8, y + 50 - oscilacion_patas), 4)
        pygame.draw.line(superficie, color_patas, (x + 20, y + 65), (x - 5, y + 75 + oscilacion_patas), 4)
        pygame.draw.line(superficie, color_patas, (x + 65, y + 35), (x + 90, y + 25 - oscilacion_patas), 4)
        pygame.draw.line(superficie, color_patas, (x + 65, y + 50), (x + 93, y + 50 + oscilacion_patas), 4)
        pygame.draw.line(superficie, color_patas, (x + 65, y + 65), (x + 90, y + 75 - oscilacion_patas), 4)

        pygame.draw.line(superficie, ERROR_COLOR, (x + 30, y + 20), (x + 15, y - 5 + oscilacion), 3)
        pygame.draw.line(superficie, ERROR_COLOR, (x + 55, y + 20), (x + 70, y - 5 - oscilacion), 3)
        pygame.draw.circle(superficie, GOLD_COLOR, (int(x + 15), int(y - 5 + oscilacion)), 4)
        pygame.draw.circle(superficie, GOLD_COLOR, (int(x + 70), int(y - 5 - oscilacion)), 4)

        rect_cuerpo = pygame.Rect(x + 15, y + 20 + int(oscilacion * 0.5), 55, 65)
        pygame.draw.rect(superficie, (45, 10, 20), rect_cuerpo, border_radius=15)
        pygame.draw.rect(superficie, ERROR_COLOR, rect_cuerpo, width=3, border_radius=15)

        pulsacion_color = int((math.sin(tiempo * 0.01) + 1) * 60)
        dinamic_red = min(255, 130 + pulsacion_color)
        pygame.draw.circle(superficie, (dinamic_red, 20, 40), (x + 42, y + 55 + int(oscilacion * 0.5)), 12)
        pygame.draw.circle(superficie, TEXT_COLOR, (x + 42, y + 55 + int(oscilacion * 0.5)), 5)

        pygame.draw.circle(superficie, GOLD_COLOR, (x + 30, y + 35 + int(oscilacion * 0.5)), 5)
        pygame.draw.circle(superficie, GOLD_COLOR, (x + 55, y + 35 + int(oscilacion * 0.5)), 5)

    def dibujar_mentor_procedural(self, superficie, x, y):
        tiempo = pygame.time.get_ticks()
        flotacion = math.sin(tiempo * 0.005) * 6
        ny = y + int(flotacion)
        
        pygame.draw.line(superficie, MENTOR_COLOR, (x + 30, ny), (x + 30, ny - 15), 3)
        color_antena = GOLD_COLOR if self.mentor_emocion == "feliz" else (ERROR_COLOR if self.mentor_emocion == "preocupado" else ACCENT_COLOR)
        pygame.draw.circle(superficie, color_antena, (x + 30, ny - 15), 5)
        
        rect_cuerpo = pygame.Rect(x, ny, 60, 50)
        pygame.draw.rect(superficie, CARD_COLOR, rect_cuerpo, border_radius=12)
        pygame.draw.rect(superficie, MENTOR_COLOR, rect_cuerpo, width=3, border_radius=12)
        
        if self.mentor_emocion == "feliz":
            pygame.draw.arc(superficie, SUCCESS_COLOR, (x + 12, ny + 15, 12, 10), 0, math.pi, 3)
            pygame.draw.arc(superficie, SUCCESS_COLOR, (x + 36, ny + 15, 12, 10), 0, math.pi, 3)
        elif self.mentor_emocion == "preocupado":
            pygame.draw.circle(superficie, ERROR_COLOR, (x + 17, ny + 23), 3)
            pygame.draw.circle(superficie, ERROR_COLOR, (x + 43, ny + 23), 3)
        else:
            pygame.draw.circle(superficie, ACCENT_COLOR, (x + 18, ny + 20), 5)
            pygame.draw.circle(superficie, ACCENT_COLOR, (x + 42, ny + 20), 5)

        self.dibujar_bocadillo_texto(superficie, x + 75, ny - 10, lado="derecha")

    def dibujar_bocadillo_texto(self, superficie, x, y, lado="derecha"):
        ancho_bocadillo = 520 if self.estado == "JUGANDO" else 380
        alto_bocadillo = 75
        
        rect_bocadillo = pygame.Rect(x, y, ancho_bocadillo, alto_bocadillo)
        pygame.draw.rect(superficie, CODE_BG_COLOR, rect_bocadillo, border_radius=10)
        
        color_borde = MENTOR_COLOR
        if self.mentor_emocion == "feliz": color_borde = SUCCESS_COLOR
        if self.mentor_emocion == "preocupado": color_borde = ERROR_COLOR
            
        pygame.draw.rect(superficie, color_borde, rect_bocadillo, width=2, border_radius=10)

        palabras = self.mentor_mensaje.split(' ')
        lineas = []
        linea_actual = ""
        for palabra in palabras:
            test_linea = linea_actual + (" " if linea_actual else "") + palabra
            if FONT_BUBBLE.size(test_linea)[0] <= (ancho_bocadillo - 20):
                linea_actual = test_linea
            else:
                lineas.append(linea_actual)
                linea_actual = palabra
        if linea_actual: lineas.append(linea_actual)
            
        for idx, linea in enumerate(lineas[:3]):
            txt_surf = FONT_BUBBLE.render(linea, True, TEXT_COLOR)
            superficie.blit(txt_surf, (x + 12, y + 10 + idx * 18))

    def crear_botones_menu(self):
        self.botones_menu = []
        lenguajes = ["C++", "Python", "Java"]
        ancho = 220
        alto = 60
        for i, leng in enumerate(lenguajes):
            bx = SCREEN_WIDTH // 2 - ancho // 2
            by = 240 + i * (alto + 25)
            self.botones_menu.append(Boton(bx, by, ancho, alto, leng, CARD_COLOR, (40, 40, 55), ACCENT_COLOR))

    def crear_botones_dificultad(self):
        self.botones_dificultad = []
        dificultades = ["Principiante", "Avanzado"]
        ancho = 240
        alto = 60
        for i, dif in enumerate(dificultades):
            bx = SCREEN_WIDTH // 2 - ancho // 2
            by = 270 + i * (alto + 30)
            color_neon = SUCCESS_COLOR if i == 0 else GOLD_COLOR
            self.botones_dificultad.append(Boton(bx, by, ancho, alto, dif, CARD_COLOR, (40, 40, 55), color_neon))

    def seleccionar_lenguaje(self, lenguaje):
        self.lenguaje_seleccionado = lenguaje
        self.estado = "MENU_DIFICULTAD"
        self.mentor_emocion = "normal"
        self.mentor_mensaje = f"Compilador de {lenguaje} listo. Elige el nivel de privilegios para la sesión."

    def comenzar_partida(self, dificultad):
        self.dificultad_seleccionada = dificultad
        self.respuestas_correctas = 0  
        self.errores_cometidos = 0      
        self.preguntas_disponibles = PREGUNTAS_POR_LENGUAJE[self.lenguaje_seleccionado][dificultad].copy()
        random.shuffle(self.preguntas_disponibles)
        self.estado = "JUGANDO"
        self.siguiente_pregunta()

    def reset_juego(self):
        self.estado = "MENU"
        self.lenguaje_seleccionado = None
        self.dificultad_seleccionada = None
        self.respuestas_correctas = 0
        self.errores_cometidos = 0
        self.mentor_emocion = "normal"
        self.mentor_mensaje = "Volviendo a la raíz del directorio. Elige un nuevo puerto de ataque."
        self.crear_botones_menu()

    def siguiente_pregunta(self):
        if not self.preguntas_disponibles:
            self.preguntas_disponibles = PREGUNTAS_POR_LENGUAJE[self.lenguaje_seleccionado][self.dificultad_seleccionada].copy()
            random.shuffle(self.preguntas_disponibles)
        if self.preguntas_disponibles:
            self.pregunta_actual = self.preguntas_disponibles.pop(0)
            self.mentor_emocion = "normal"
            self.mentor_mensaje = "Hint: " + self.pregunta_actual.get("pista", "")
            self.crear_botones_opciones()

    def crear_botones_opciones(self):
        self.botones_opciones = []
        x_base = 60
        y_base = 475  
        ancho = 410
        alto = 75 
        for i, opcion in enumerate(self.pregunta_actual["opciones"]):
            col = i % 2
            row = i // 2
            bx = x_base + col * (ancho + 50)
            by = y_base + row * (alto + 15)
            btn = Boton(bx, by, ancho, alto, opcion, CARD_COLOR, (42, 42, 58), ACCENT_COLOR)
            self.botones_opciones.append(btn)

    def procesar_respuesta(self, indice_seleccionado):
        global screen  # Se solucionó la variable sin ámbito global
        if self.estado != "JUGANDO": return

        if indice_seleccionado == self.pregunta_actual["correcta"]:
            self.respuestas_correctas += 1 
            if SONIDO_CORRECTO: SONIDO_CORRECTO.play()
            self.mentor_emocion = "feliz"
            self.mentor_mensaje = "¡Código inyectado con éxito! Segmento de memoria parcheado."
        else:
            self.errores_cometidos += 1
            screen.fill(ERROR_COLOR)
            pygame.display.flip()
            pygame.time.delay(70)
            if SONIDO_INCORRECTO: SONIDO_INCORRECTO.play()
            self.mentor_emocion = "preocupado"
            self.mentor_mensaje = f"¡Warning! Error detectado en tiempo de ejecución."

        if self.errores_cometidos >= 4:
            self.estado = "DERROTA"
            self.mentor_mensaje = "Fatal Error: Overflow del sistema. El Bug ha tomado el control."
        elif self.respuestas_correctas >= 3:
            self.estado = "VICTORIA"
            self.mentor_mensaje = "¡Parche total aplicado! Kernel asegurado contra amenazas."
        else:
            self.siguiente_pregunta()

    def dibujar_barras_vida(self):
        pygame.draw.rect(screen, (20, 20, 30), (60, 215, 250, 26), border_radius=5)
        pygame.draw.rect(screen, (20, 20, 30), (470, 215, 250, 26), border_radius=5)

        vidas_jugador = max(0, 4 - self.errores_cometidos)
        ancho_barra_j = int(246 * (vidas_jugador / 4))
        if ancho_barra_j > 0:
            pygame.draw.rect(screen, ACCENT_COLOR, (62, 217, ancho_barra_j, 22), border_radius=4)
        
        vidas_bug = max(0, 3 - self.respuestas_correctas)
        ancho_barra_b = int(246 * (vidas_bug / 3))
        if ancho_barra_b > 0:
            pygame.draw.rect(screen, ERROR_COLOR, (472, 217, ancho_barra_b, 22), border_radius=4)

        lbl_j = FONT_BTN.render(f"INTEGRIDAD: {vidas_jugador*25}%", True, TEXT_COLOR)
        lbl_b = FONT_BTN.render(f"BUG THREAT: {vidas_bug*33}%", True, ERROR_COLOR)
        screen.blit(lbl_j, (60, 190))
        screen.blit(lbl_b, (470, 190))

    def dibujar_pantalla_inicio(self):
        self.dibujar_fondo_cyber(screen)
        
        for i in range(4, 0, -1):
            txt_glow = FONT_TITLE.render("C O D E Q U E S T", True, (0, 100, 150))
            screen.blit(txt_glow, (SCREEN_WIDTH // 2 - txt_glow.get_width() // 2 + i, 150 + i))
            
        txt_main = FONT_TITLE.render("C O D E Q U E S T", True, ACCENT_COLOR)
        txt_sub = FONT_SUBTITLE.render("[ EL ATAQUE DEL BUG ANIMADO ]", True, GOLD_COLOR)
        
        screen.blit(txt_main, (SCREEN_WIDTH // 2 - txt_main.get_width() // 2, 150))
        screen.blit(txt_sub, (SCREEN_WIDTH // 2 - txt_sub.get_width() // 2, 220))
        
        pygame.draw.line(screen, ACCENT_COLOR, (SCREEN_WIDTH // 2 - 250, 265), (SCREEN_WIDTH // 2 + 250, 265), 2)
        
        self.dibujar_bug_procedural(screen, SCREEN_WIDTH // 2 - 45, 320)
        self.btn_iniciar_juego.dibujar(screen)

    def dibujar_todo(self):
        if self.estado == "INICIO":
            self.dibujar_pantalla_inicio()
            return

        self.dibujar_fondo_cyber(screen)

        titulo = FONT_TITLE.render("TERMINAL://CODEQUEST_CORE", True, ACCENT_COLOR)
        screen.blit(titulo, (50, 15))
        pygame.draw.line(screen, ACCENT_COLOR, (50, 75), (940, 75), 2)

        if self.estado in ["MENU_DIFICULTAD", "JUGANDO"]:
            self.btn_volver.dibujar(screen)

        if self.estado == "MENU":
            self.dibujar_mentor_procedural(screen, 50, 540) 
            sub_menu = FONT_TEXT.render("> SELECCIONAR SUBSISTEMA DE LENGUAJE:", True, TEXT_COLOR)
            screen.blit(sub_menu, (SCREEN_WIDTH // 2 - sub_menu.get_width() // 2, 150))
            for btn in self.botones_menu:
                btn.dibujar(screen)

        elif self.estado == "MENU_DIFICULTAD":
            self.dibujar_mentor_procedural(screen, 50, 540)
            sub_menu = FONT_TEXT.render(f"> CONFIGURAR PRIVILEGIOS DE ACCESO -> {self.lenguaje_seleccionado}:", True, GOLD_COLOR)
            screen.blit(sub_menu, (SCREEN_WIDTH // 2 - sub_menu.get_width() // 2, 170))
            for btn in self.botones_dificultad:
                btn.dibujar(screen)

        elif self.estado == "JUGANDO":
            self.dibujar_barras_vida()
            self.dibujar_bug_procedural(screen, 780, 140)
            self.dibujar_mentor_procedural(screen, 60, 95)

            tipo_pregunta = self.pregunta_actual.get("tipo", "teorica")

            if tipo_pregunta == "teorica":
                quad_pregunta = pygame.Rect(60, 265, 870, 185)
                pygame.draw.rect(screen, CARD_COLOR, quad_pregunta, border_radius=10)
                pygame.draw.rect(screen, ACCENT_COLOR, quad_pregunta, width=2, border_radius=10)

                texto_p = self.pregunta_actual["pregunta"]
                if len(texto_p) > 70:
                    p1 = FONT_TEXT.render(texto_p[:70] + "-", True, TEXT_COLOR)
                    p2 = FONT_TEXT.render(texto_p[70:], True, TEXT_COLOR)
                    screen.blit(p1, (80, 320))
                    screen.blit(p2, (80, 350))
                else:
                    p_surf = FONT_TEXT.render(texto_p, True, TEXT_COLOR)
                    screen.blit(p_surf, (80, 335))
            
            elif tipo_pregunta == "completar":
                texto_p = self.pregunta_actual["pregunta"]
                p_surf = FONT_TEXT.render("> " + texto_p, True, GOLD_COLOR)
                screen.blit(p_surf, (60, 255))

                quad_codigo = pygame.Rect(60, 285, 870, 165)
                pygame.draw.rect(screen, CODE_BG_COLOR, quad_codigo, border_radius=8)
                pygame.draw.rect(screen, MENTOR_COLOR, quad_codigo, width=2, border_radius=8)

                lineas_codigo = self.pregunta_actual["codigo"].split('\n')
                for idx, linea in enumerate(lineas_codigo):
                    linea_render = linea.replace("_______", "[ EXPR_REQ ]")
                    cod_surf = FONT_CODE.render(linea_render, True, (0, 255, 150)) 
                    screen.blit(cod_surf, (80, 305 + idx * 22))

            for btn in self.botones_opciones:
                btn.dibujar(screen)

        elif self.estado in ["VICTORIA", "DERROTA"]:
            self.dibujar_pantalla_final()

    def dibujar_pantalla_final(self):
        if self.estado == "VICTORIA":
            color_borde = SUCCESS_COLOR
            msg_resultado = ">>> SYSTEM PURGED SUCCESSFUL <<<"
            detalle_resultado = f"Estabilidad del kernel de {self.lenguaje_seleccionado} al 100%."
            color_titulo = SUCCESS_COLOR
        else:
            color_borde = ERROR_COLOR
            msg_resultado = ">>> CRITICAL CORE DUMP DUMP <<<"
            detalle_resultado = f"Infección masiva en el sector {self.lenguaje_seleccionado}."
            color_titulo = ERROR_COLOR

        rect_centro = pygame.Rect(SCREEN_WIDTH // 2 - 300, 130, 600, 420)
        pygame.draw.rect(screen, CARD_COLOR, rect_centro, border_radius=15)
        
        for i in range(3, 0, -1):
            pygame.draw.rect(screen, color_borde, rect_centro.inflate(i*2, i*2), width=1, border_radius=15)

        txt_fin = FONT_SUBTITLE.render(msg_resultado, True, color_titulo)
        screen.blit(txt_fin, (SCREEN_WIDTH // 2 - txt_fin.get_width() // 2, 170))

        txt_detalle = FONT_TEXT.render(detalle_resultado, True, TEXT_COLOR)
        screen.blit(txt_detalle, (SCREEN_WIDTH // 2 - txt_detalle.get_width() // 2, 220))

        pygame.draw.line(screen, color_borde, (SCREEN_WIDTH // 2 - 250, 260), (SCREEN_WIDTH // 2 + 250, 260), 2)

        lbl_mentor_end = FONT_TEXT.render("Log de Devy Asistente:", True, MENTOR_COLOR)
        screen.blit(lbl_mentor_end, (SCREEN_WIDTH // 2 - lbl_mentor_end.get_width() // 2, 280))
        
        palabras = self.mentor_mensaje.split(' ')
        lineas = []
        linea_actual = ""
        ancho_maximo_texto = 520
        
        for palabra in palabras:
            test_linea = linea_actual + (" " if linea_actual else "") + palabra
            if FONT_BUBBLE.size(test_linea)[0] <= ancho_maximo_texto:
                linea_actual = test_linea
            else:
                lineas.append(linea_actual)
                linea_actual = palabra
        if linea_actual: lineas.append(linea_actual)

        for idx, linea in enumerate(lineas):
            txt_m_end = FONT_BUBBLE.render(linea, True, TEXT_COLOR)
            screen.blit(txt_m_end, (SCREEN_WIDTH // 2 - txt_m_end.get_width() // 2, 315 + idx * 20))

        self.btn_repetir.dibujar(screen)
        self.btn_menu_principal.dibujar(screen)

async def main():
    inicializar_recursos()
    juego = Juego()
    reloj = pygame.time.Clock()

    while True:
        pos_mouse = pygame.mouse.get_pos()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if juego.estado == "INICIO":
                    if juego.btn_iniciar_juego.rect.collidepoint(pos_mouse):
                        juego.estado = "MENU"
                    continue

                if juego.estado in ["MENU_DIFICULTAD", "JUGANDO"]:
                    if juego.btn_volver.rect.collidepoint(pos_mouse):
                        juego.reset_juego()
                        continue 

                if juego.estado == "MENU":
                    lenguajes = ["C++", "Python", "Java"]
                    for i, btn in enumerate(juego.botones_menu):
                        if btn.rect.collidepoint(pos_mouse):
                            juego.seleccionar_lenguaje(lenguajes[i])
                            break
                
                elif juego.estado == "MENU_DIFICULTAD":
                    dificultades = ["Principiante", "Avanzado"]
                    for i, btn in enumerate(juego.botones_dificultad):
                        if btn.rect.collidepoint(pos_mouse):
                            juego.comenzar_partida(dificultades[i])
                            break
                            
                elif juego.estado == "JUGANDO":
                    for i, btn in enumerate(juego.botones_opciones):
                        if btn.rect.collidepoint(pos_mouse):
                            juego.procesar_respuesta(i)
                            break
                
                elif juego.estado in ["VICTORIA", "DERROTA"]:
                    if juego.btn_repetir.rect.collidepoint(pos_mouse):
                        juego.comenzar_partida(juego.dificultad_seleccionada)
                    elif juego.btn_menu_principal.rect.collidepoint(pos_mouse):
                        juego.reset_juego()

        if juego.estado == "INICIO":
            juego.btn_iniciar_juego.verificar_hover(pos_mouse)
        elif juego.estado in ["MENU_DIFICULTAD", "JUGANDO"]:
            juego.btn_volver.verificar_hover(pos_mouse)

        if juego.estado == "MENU":
            for btn in juego.botones_menu: btn.verificar_hover(pos_mouse)
        elif juego.estado == "MENU_DIFICULTAD":
            for btn in juego.botones_dificultad: btn.verificar_hover(pos_mouse)
        elif juego.estado == "JUGANDO":
            for btn in juego.botones_opciones: btn.verificar_hover(pos_mouse)
        elif juego.estado in ["VICTORIA", "DERROTA"]:
            juego.btn_repetir.verificar_hover(pos_mouse)
            juego.btn_menu_principal.verificar_hover(pos_mouse)

        juego.dibujar_todo()
        pygame.display.flip()
        
        reloj.tick(60)
        await asyncio.sleep(0)

if __name__ == "__main__":
    asyncio.run(main())