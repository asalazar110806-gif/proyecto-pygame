import pygame
import sys
import random
import math

# Inicialización de Pygame y el Mezclador de Sonido
pygame.init()
pygame.mixer.init()

# Dimensiones de la pantalla
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("CodeQuest")

# --- PALETA DE COLORES CYBERPUNK / IDE NEON ---
BG_COLOR = (15, 15, 22)         # Fondo ultra oscuro azulado
CARD_COLOR = (28, 28, 40)       # Gris azulado oscuro para tarjetas
TEXT_COLOR = (240, 240, 245)     # Blanco brillante
ACCENT_COLOR = (0, 233, 255)     # Cían Neón / Azul Eléctrico
SUCCESS_COLOR = (57, 255, 20)    # Verde Neón / Matrix
ERROR_COLOR = (255, 7, 58)       # Rojo Neón / Alerta
GOLD_COLOR = (255, 211, 0)       # Amarillo Neón
MENTOR_COLOR = (188, 19, 254)    # Púrpura Neón
CODE_BG_COLOR = (10, 10, 14)     # Fondo negro profundo para código

# Variables globales
FONT_TEXT = None
FONT_BTN = None
FONT_TITLE = None
FONT_SUBTITLE = None  
FONT_BUBBLE = None
FONT_CODE = None  

SONIDO_CORRECTO = None
SONIDO_INCORRECTO = None

# Lista para el sistema de partículas de fondo
PARTICULAS_FONDO = []

def inicializar_recursos():
    global FONT_TEXT, FONT_BTN, FONT_TITLE, FONT_SUBTITLE, FONT_BUBBLE, FONT_CODE
    global SONIDO_CORRECTO, SONIDO_INCORRECTO, PARTICULAS_FONDO
    
    # Fuentes
    FONT_TEXT = pygame.font.SysFont("monospace", 18, bold=True)
    FONT_BTN = pygame.font.SysFont("monospace", 15, bold=True) 
    FONT_TITLE = pygame.font.SysFont("Impact", 46) # Fuente con más impacto visual
    FONT_SUBTITLE = pygame.font.SysFont("monospace", 22, bold=True)
    FONT_BUBBLE = pygame.font.SysFont("monospace", 14, italic=True)
    FONT_CODE = pygame.font.SysFont("Consolas", 16, bold=True) 
    
    # Inicializar partículas de fondo (Estrellas/Data stream)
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
        print(f"Error música: {e}")

# Banco de Preguntas (Mantenido intacto)
PREGUNTAS_POR_LENGUAJE = {
    "C++": {
        "Principiante": [
            {
                "tipo": "teorica",
                "pregunta": "¿Cómo se muestra un mensaje en la consola en C++ de forma estándar?",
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
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la estructura condicional para verificar si es mayor de edad:",
                "codigo": "int edad = 20;\n_______ (edad >= 18) {\n    std::cout << \"Acceso permitido\";\n}",
                "opciones": ["if", "while", "switch", "when"],
                "correcta": 0,
                "pista": "Es la palabra clave para la condicional 'si' en inglés."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es el operador utilizado para liberar la memoria dinámica asignada con 'new'?",
                "opciones": ["free", "release", "delete", "drop"],
                "correcta": 2,
                "pista": "Es el operador nativo que acompaña a 'new' en la gestión de memoria manual de C++."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el bucle for para que itere exactamente 5 veces:",
                "codigo": "for (int i = 0; i _______ 5; i++) {\n    std::cout << i;\n}",
                "opciones": ["<", "<=", ">", "=="],
                "correcta": 0,
                "pista": "Si empezamos desde 0, queremos que termine justo antes de llegar al 5."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué valor lógico devuelve una expresión en C++ si el resultado es falso?",
                "opciones": ["-1", "null", "0", "false_value"],
                "correcta": 2,
                "pista": "En C++ clásico, el tipo booleano se representa internamente con enteros, donde el cero es falso."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para declarar una constante entera correctamente:",
                "codigo": "_______ int PUERTO = 8080;\n// PUERTO no puede cambiar su valor",
                "opciones": ["define", "immutable", "const", "static"],
                "correcta": 2,
                "pista": "Es la palabra clave estándar para especificar que el valor de una variable es de solo lectura."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Para qué sirve el operador de resolución de ámbito (::) en C++?",
                "opciones": ["Para comparar dos variables", "Para acceder a miembros de un namespace o clase", "Para destruir un puntero", "Para concatenar cadenas"],
                "correcta": 1,
                "pista": "Lo utilizas siempre que escribes cosas como 'std::cout'."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para leer un número entero desde el teclado:",
                "codigo": "int codigo;\nstd::_______ >> codigo;",
                "opciones": ["cin", "input", "scanf", "read"],
                "correcta": 0,
                "pista": "Es el flujo de entrada estándar, hermano de 'cout' (significa Character Input)."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la condición para que el bucle while sea infinito:",
                "codigo": "while (_______) {\n    std::cout << \"Procesando loop...\";\n}",
                "opciones": ["false", "null", "true", "0"],
                "correcta": 2,
                "pista": "El bucle continuará ejecutándose eternamente mientras la condición sea verdadera."
            }
        ],
        "Avanzado": [
            {
                "tipo": "completar",
                "pregunta": "Completa la plantilla (Template) genérica para que reciba cualquier tipo T:",
                "codigo": "_______ <typename T>\nT obtenerMax(T a, T b) {\n    return (a > b) ? a : b;\n}",
                "opciones": ["class", "generic", "template", "void"],
                "correcta": 2,
                "pista": "Es la palabra clave nativa de C++ para habilitar programación genérica."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el puntero inteligente para que gane un objeto de forma única:",
                "codigo": "std::_______<MiClase> ptr = std::make_unique<MiClase>();",
                "opciones": ["shared_ptr", "unique_ptr", "auto_ptr", "weak_ptr"],
                "correcta": 1,
                "pista": "Es el puntero que no permite duplicar su propiedad, asegurando un dueño único."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué es la semántica de movimiento (Move Semantics) introducida en C++11?",
                "opciones": ["Mover variables de un hilo a otro", "Copiar datos rápidamente", "Transferir recursos sin duplicarlos", "Optimizar bucles condicionales"],
                "correcta": 2,
                "pista": "Evita copias costosas en memoria transfiriendo la propiedad de un recurso."
            },
            {
                "tipo": "completar",
                "pregunta": "Usa el constructor correcto para interceptar una referencia R-value y mover recursos:",
                "codigo": "MiClase(MiClase_______ otra) {\n    this->datos = otra.datos;\n    otra.datos = nullptr;\n}",
                "opciones": ["&", "&&", "*", "const &"],
                "correcta": 1,
                "pista": "El doble ampersand representa una referencia r-value lista para ser movida."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué problema de la herencia múltiple resuelve el uso de la herencia virtual (virtual inheritance)?",
                "opciones": ["El problema del Diamante", "La fuga de memoria", "El desbordamiento de pila", "La falta de polimorfismo"],
                "correcta": 0,
                "pista": "Ocurre cuando una clase hereda de dos superclases que comparten un ancestro común, duplicando atributos."
            },
            {
                "tipo": "completar",
                "pregunta": "Usa la palabra clave para deducir el tipo de variable automáticamente en compilación:",
                "codigo": "_______ resultado = calcularFactorial(15);\n// El compilador infiere el tipo exacto",
                "opciones": ["var", "auto", "decltype", "dynamic"],
                "correcta": 1,
                "pista": "Introducida en C++11, simplifica la sintaxis al evitar escribir tipos complejos como iteradores."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es la principal ventaja de definir una función como 'inline'?",
                "opciones": ["Permite que sea asíncrona", "Sustituye la llamada en el código reduciendo la sobrecarga de ejecución", "Hace que gaste menos memoria RAM", "Permite heredarla de forma privada"],
                "correcta": 1,
                "pista": "El compilador intenta reemplazar el llamado de la función directamente por su cuerpo."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la expresión para forzar un casteo explícito seguro en tiempo de compilación:",
                "codigo": "Base* b = new Derivada();\nDerivada* d = ________cast<Derivada*>(b);",
                "opciones": ["static", "dynamic", "reinterpret", "const"],
                "correcta": 1,
                "pista": "Se utiliza para downcasting seguro en polimorfismo; devuelve nullptr si la conversión falla en runtime."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la declaración para deshabilitar que una clase pueda usarse como clase base (herencia):",
                "codigo": "class Servidor Secure _______ {\n    // No se puede heredar de esta clase\n};",
                "opciones": ["sealed", "private", "final", "static"],
                "correcta": 2,
                "pista": "Es el mismo modificador que se añade a funciones virtuales para evitar que sean sobrescritas."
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
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la definición de la función para que retorne el doble de un número:",
                "codigo": "_______ calcular_doble(n):\n    return n * 2",
                "opciones": ["function", "void", "def", "func"],
                "correcta": 2,
                "pista": "Es la abreviatura de 'define' en Python."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el bucle para iterar sobre los elementos de la lista:",
                "codigo": "frutas = [\"manzana\", \"pera\"]\nfor f _______ frutas:\n    print(f)",
                "opciones": ["in", "on", "at", "inside"],
                "correcta": 0,
                "pista": "Buscamos la palabra clave de pertenencia en Python."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué tipo de dato es inmutable en Python entre las siguientes opciones?",
                "opciones": ["Listas", "Diccionarios", "Tuplas", "Conjuntos"],
                "correcta": 2,
                "pista": "Se definen con paréntesis () y sus elementos no pueden ser alterados tras su creación."
            },
            {
                "tipo": "completar",
                "pregunta": "Añade un bloque para capturar excepciones si ocurre una división por cero:",
                "codigo": "try:\n    res = 10 / 0\n_______ ZeroDivisionError:\n    res = 0",
                "opciones": ["catch", "except", "rescue", "finally"],
                "correcta": 1,
                "pista": "A diferencia de otros lenguajes que usan 'catch', Python usa esta palabra."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué método se utiliza en Python para agregar un elemento al final de una lista?",
                "opciones": ["add()", "push()", "append()", "insert()"],
                "correcta": 2,
                "pista": "Modifica la lista original añadiendo el nuevo objeto al último índice disponible."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para convertir una cadena de texto en un número entero:",
                "codigo": "texto_id = \"1024\"\nnumero_id = _______(texto_id)",
                "opciones": ["str", "int", "float", "cast"],
                "correcta": 1,
                "pista": "Es el constructor del tipo de dato numérico entero."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué operador se utiliza en Python para realizar una división entera (descartando decimales)?",
                "opciones": ["/", "//", "%", "div"],
                "correcta": 1,
                "pista": "Es el doble de la barra inclinada convencional."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la sintaxis para verificar si una clave existe dentro de un diccionario:",
                "codigo": "usuario = {\"rol\": \"admin\"}\nif \"rol\" _______ usuario:\n    print(\"Acceso permitido\")",
                "opciones": ["in", "has", "exists", "inside"],
                "correcta": 0,
                "pista": "Operador de pertenencia estándar, idéntico al usado en bucles 'for'."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la estructura para asegurar que un archivo se cierre solo al terminar:",
                "codigo": "_______ open(\"logs.txt\") as archivo:\n    contenido = archivo.read()",
                "opciones": ["using", "try", "with", "manage"],
                "correcta": 2,
                "pista": "Inicia un gestor de contexto (context manager) nativo de Python."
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
            },
            {
                "tipo": "completar",
                "pregunta": "Usa el método dunder correcto para evitar la creación de un __dict__ interno y ahorrar memoria:",
                "codigo": "class Persona:\n    _______ = ('nombre', 'edad')\n    def __init__(self, n, e):\n        self.nombre = n\n        self.edad = e",
                "opciones": ["__slots__", "__props__", "__dict__", "__frozen__"],
                "correcta": 0,
                "pista": "Sirve para prefijar los atributos permitidos de forma estática."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es la diferencia principal entre un Decorador y una Metaclase?",
                "opciones": ["No hay diferencia", "Decoradores modifican funciones, Metaclases modifican la creación de clases", "Metaclases solo sirven para herencia múltiple", "Decoradores consumen menos memoria global"],
                "correcta": 1,
                "pista": "Las metaclases actúan como fábricas/planos para construir las clases en sí mismas."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el gestor de contexto usando el método dunder de cierre obligatorio:",
                "codigo": "class Archivo:\n    def __enter__(self):\n        return self\n    def _______(self, exc_type, exc_val, exc_tb):\n        print('Cerrando')",
                "opciones": ["__exit__", "__close__", "__del__", "__stop__"],
                "correcta": 0,
                "pista": "Es la pareja del método '__enter__' para la sentencia 'with'."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué es una List Comprehension en Python?",
                "opciones": ["Un método para ordenar listas complejas", "Una sintaxis compacta para crear listas a partir de otras secuencias", "Una librería externa de optimización matemática", "Una estructura que no admite datos duplicados"],
                "correcta": 1,
                "pista": "Te permite escribir un bucle 'for' y condicionales dentro de corchetes [] en una sola línea."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el decorador para definir un método que pertenece a la clase y no a la instancia:",
                "codigo": "class Config:\n    _______ \n    def cargar_defecto(cls):\n        return cls()",
                "opciones": ["@staticmethod", "@classmethod", "@property", "@instancemethod"],
                "correcta": 1,
                "pista": "Recibe implícitamente la clase como primer parámetro ('cls') en lugar de 'self'."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cómo difiere una 'shallow copy' (copia superficial) de una 'deep copy' (copia profunda) en Python?",
                "opciones": ["La copia superficial no clona objetos anidados; solo copia sus referencias", "La copia profunda destruye el objeto original", "La copia superficial solo sirve para strings", "No difieren en absoluto"],
                "correcta": 0,
                "pista": "Si modificas un objeto anidado en una copia superficial, la lista original también cambiará."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa los argumentos empaquetados por palabra clave (diccionario) en la función:",
                "codigo": "def registrar_ajustes(titulo, _______opciones):\n    for clave, valor in opciones.items():\n        print(clave)",
                "opciones": ["*", "**", "kwargs", "dict"],
                "correcta": 1,
                "pista": "Se utiliza el doble asterisco antes del nombre del parámetro."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para heredar de múltiples clases base simultáneamente:",
                "codigo": "class RobotVolador(Robot, _______):\n    def __init__(self):\n        super().__init__()",
                "opciones": ["Dron", "extends Dron", "with Dron", "interface Dron"],
                "correcta": 0,
                "pista": "Python soporta herencia múltiple nativa simplemente separando las clases por comas."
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
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el método principal 'main' requerido para arrancar la aplicación Java:",
                "codigo": "public class App {\n    public static _______ main(String[] args) {\n        System.out.println(\"Booting...\");\n    }\n}",
                "opciones": ["int", "String", "void", "Run"],
                "correcta": 2,
                "pista": "Indica que el método principal no retorna ningún valor al sistema operativo."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la herencia para que la clase 'Perro' herede los atributos de 'Animal':",
                "codigo": "public class Perro _______ Animal {\n    // Atributos específicos\n}",
                "opciones": ["implements", "extends", "inherits", "with"],
                "correcta": 1,
                "pista": "Indica que estás expandiendo las capacidades de una superclase."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué tipo de dato usarías para almacenar un único carácter con comillas simples?",
                "opciones": ["String", "char", "Character", "byte"],
                "correcta": 1,
                "pista": "Es un tipo primitivo de 16 bits que almacena caracteres Unicode."
            },
            {
                "tipo": "completar",
                "pregunta": "Inicializa correctamente una instancia de tipo ArrayList en Java:",
                "codigo": "List<String> lista = _______ ArrayList<>();",
                "opciones": ["make", "create", "new", "instanceof"],
                "correcta": 2,
                "pista": "Es la palabra reservada en Java para instanciar cualquier objeto en memoria (Heap)."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es la función del recolector de basura (Garbage Collector) en la JVM?",
                "opciones": ["Optimizar la velocidad de los bucles", "Liberar automáticamente la memoria ocupada por objetos sin referencia", "Compilar el código a lenguaje máquina", "Cifrar las variables sensibles"],
                "correcta": 1,
                "pista": "Evita tener que usar destructores o llamadas manuales de liberación como en C++."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el tipo de dato correcto para almacenar un valor de verdadero o falso:",
                "codigo": "_______ estaActivo = true;",
                "opciones": ["bool", "Boolean", "boolean", "bit"],
                "correcta": 2,
                "pista": "Buscamos el tipo primitivo en Java, el cual se escribe completamente en minúsculas."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué sucede si intentas modificar el valor de una variable declarada como 'final'?",
                "opciones": ["El valor cambia sin problemas", "Se genera un error de compilación", "La variable pasa a valer cero", "El programa se detiene en runtime"],
                "correcta": 1,
                "pista": "La palabra 'final' bloquea el valor volviendo a la variable una constante."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el código para evaluar múltiples casos discretos de una variable:",
                "codigo": "int fase = 2;\n_______ (fase) {\n    case 1: break;\n}",
                "opciones": ["if", "match", "select", "switch"],
                "correcta": 3,
                "pista": "Es la estructura condicional múltiple basada en casos."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el método para obtener la longitud total de un String en Java:",
                "codigo": "String pass = \"admin123\";\nint tamano = pass._______();",
                "opciones": ["length", "size", "length()", "size()"],
                "correcta": 2,
                "pista": "A diferencia de los arrays (.length), en los objetos String es un método con paréntesis."
            }
        ],
        "Avanzado": [
            {
                "tipo": "completar",
                "pregunta": "Completa la expresión Lambda usando el API de Streams para filtrar los números pares:",
                "codigo": "List<Integer> pares = numeros.stream()\n    .filter(n -> n % 2 _______ 0)\n    .collect(Collectors.toList());",
                "opciones": ["=", "==", "equals", "is"],
                "correcta": 1,
                "pista": "Operador relacional de igualdad de primitivos en Java."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es el propósito fundamental de la palabra clave 'volatile' en entornos multihilo?",
                "opciones": ["Evitar que la variable sea modificada", "Forzar la lectura/escritura directamente en la memoria principal", "Optimizar la recolección de basura", "Hacer que el método sea asíncrono"],
                "correcta": 1,
                "pista": "Garantiza la visibilidad de los cambios de una variable a través de hilos distintos sin pasar por cachés locales."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la declaración para que la variable de clase no pueda ser modificada ni heredada:",
                "codigo": "public static _______ int MAX_CONEXIONES = 100;",
                "opciones": ["constant", "immutable", "final", "static_cast"],
                "correcta": 2,
                "pista": "Equivale a definir una constante en Java y previene su reasignación."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el uso de Genéricos para restringir que el tipo T sea subclase de Número:",
                "codigo": "public class Caja<T _______ Number> {\n    private T elemento;\n}",
                "opciones": ["extends", "implements", "super", "instanceof"],
                "correcta": 0,
                "pista": "Incluso para interfaces o clases, la delimitación superior (Upper Bound) en genéricos usa esta palabra clave."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Cuál es la diferencia entre los métodos 'equals()' y el operador '==' al comparar objetos en Java?",
                "opciones": ["No hay diferencia", "'==' compara la referencia de memoria; 'equals()' evalúa el contenido", "'equals()' es exclusivo de enteros", "'==' es más lento"],
                "correcta": 1,
                "pista": "Dos strings con el mismo texto creados por separado tendrán distintas direcciones de memoria (== dará false)."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa el bloque para garantizar que un recurso se cierre pase lo que pase (Try-with-resources):",
                "codigo": "try (BufferedReader br = _______ BufferedReader(new FileReader(\"data.txt\"))) {\n    System.out.println(br.readLine());\n}",
                "opciones": ["open", "new", "make", "create"],
                "correcta": 1,
                "pista": "Instancia el objeto AutoCloseable dentro del paréntesis del try."
            },
            {
                "tipo": "teorica",
                "pregunta": "¿Qué es la clase 'Optional' introducida en Java 8?",
                "opciones": ["Una interfaz para hilos secundarios", "Un contenedor para encapsular la existencia o ausencia de valores y evitar NullPointerException", "Un tipo de dato primitivo alternativo", "Un formateador de bases de datos"],
                "correcta": 1,
                "pista": "Te obliga a comprobar explícitamente si un valor está presente antes de usarlo."
            },
            {
                "tipo": "completar",
                "pregunta": "Completa la declaración de un registro (Record) introducido en Java 16 para datos inmutables:",
                "codigo": "public _______ Punto(int x, int y) { }",
                "opciones": ["class", "record", "struct", "data"],
                "correcta": 1,
                "pista": "Es una palabra clave especial que genera automáticamente getters, constructor, equals y hashCode."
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
        # Efecto de escala pequeña al pasar el ratón por encima para dar dinamismo
        dibujar_rect = self.rect.copy()
        if self.is_hovered:
            dibujar_rect.inflate_ip(4, 4)
            # Brillo de fondo de neón (sombra brillante)
            for i in range(3, 0, -1):
                pygame.draw.rect(superficie, self.neon_color, dibujar_rect.inflate(i*2, i*2), width=1, border_radius=8)

        pygame.draw.rect(superficie, self.color_actual, dibujar_rect, border_radius=8)
        pygame.draw.rect(superficie, self.neon_color if self.is_hovered else (100, 100, 130), dibujar_rect, width=2, border_radius=8)
        
        # Procesamiento de texto adaptado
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
        
        # 1. Dibujar una cuadrícula tecnológica sutil
        for x in range(0, SCREEN_WIDTH, 40):
            pygame.draw.line(superficie, (25, 25, 35), (x, 0), (x, SCREEN_HEIGHT), 1)
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(superficie, (25, 25, 35), (0, y), (SCREEN_WIDTH, y), 1)
            
        # 2. Dibujar y actualizar partículas de datos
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

        # Brillo exterior del bug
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
            
        if self.mentor_emocion == "feliz":
            pygame.draw.arc(superficie, SUCCESS_COLOR, (x + 22, ny + 28, 16, 12), math.pi, 2 * math.pi, 2)
        elif self.mentor_emocion == "preocupado":
            pygame.draw.arc(superficie, ERROR_COLOR, (x + 22, ny + 32, 16, 12), 0, math.pi, 2)
        else:
            pygame.draw.line(superficie, TEXT_COLOR, (x + 22, ny + 34), (x + 38, ny + 34), 2)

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
        
        if lado == "derecha":
            pygame.draw.polygon(superficie, CODE_BG_COLOR, [(x, y + 30), (x - 12, y + 35), (x, y + 40)])
            pygame.draw.line(superficie, color_borde, (x, y + 30), (x - 12, y + 35), 2)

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
        if self.estado != "JUGANDO": return

        if indice_seleccionado == self.pregunta_actual["correcta"]:
            self.respuestas_correctas += 1 
            if SONIDO_CORRECTO: SONIDO_CORRECTO.play()
            self.mentor_emocion = "feliz"
            self.mentor_mensaje = "¡Código inyectado con éxito! Segmento de memoria parcheado."
        else:
            self.errores_cometidos += 1
            # Destello de error de pantalla completa
            screen.fill(ERROR_COLOR)
            pygame.display.flip()
            pygame.time.delay(70)
            if SONIDO_INCORRECTO: SONIDO_INCORRECTO.play()
            self.mentor_emocion = "preocupado"
            self.mentor_mensaje = f"¡Warning! Error detectado en tiempo de ejecución."

        self.dibujar_todo()
        pygame.display.flip()
        
        if self.errores_cometidos >= 4:
            self.estado = "DERROTA"
            self.mentor_mensaje = "Fatal Error: Overflow del sistema. El Bug ha tomado el control."
            pygame.time.delay(1000)
        elif self.respuestas_correctas >= 3:
            self.estado = "VICTORIA"
            self.mentor_mensaje = "¡Parche total aplicado! Kernel asegurado contra amenazas."
            pygame.time.delay(1000)

        pygame.time.delay(1800)
        if self.estado == "JUGANDO": self.siguiente_pregunta()

    def dibujar_barras_vida(self):
        # Fondo decorativo para los contenedores de vida/energía
        pygame.draw.rect(screen, (20, 20, 30), (60, 215, 250, 26), border_radius=5)
        pygame.draw.rect(screen, (20, 20, 30), (470, 215, 250, 26), border_radius=5)

        # Barra del Jugador (Azul/Verde)
        vidas_jugador = max(0, 4 - self.errores_cometidos)
        ancho_barra_j = int(246 * (vidas_jugador / 4))
        if ancho_barra_j > 0:
            pygame.draw.rect(screen, ACCENT_COLOR, (62, 217, ancho_barra_j, 22), border_radius=4)
        
        # Barra del Bug (Rojo)
        vidas_bug = max(0, 3 - self.respuestas_correctas)
        ancho_barra_b = int(246 * (vidas_bug / 3))
        if ancho_barra_b > 0:
            pygame.draw.rect(screen, ERROR_COLOR, (472, 217, ancho_barra_b, 22), border_radius=4)

        # Etiquetas de estado estilizadas
        lbl_j = FONT_BTN.render(f"INTEGRIDAD: {vidas_jugador*25}%", True, TEXT_COLOR)
        lbl_b = FONT_BTN.render(f"BUG THREAT: {vidas_bug*33}%", True, ERROR_COLOR)
        screen.blit(lbl_j, (60, 190))
        screen.blit(lbl_b, (470, 190))

    def dibujar_pantalla_inicio(self):
        self.dibujar_fondo_cyber(screen)
        
        # Efecto brillo de título centralizado
        for i in range(4, 0, -1):
            txt_glow = FONT_TITLE.render("C O D E Q U E S T", True, (0, 100, 150))
            screen.blit(txt_glow, (SCREEN_WIDTH // 2 - txt_glow.get_width() // 2 + i, 150 + i))
            
        txt_main = FONT_TITLE.render("C O D E Q U E S T", True, ACCENT_COLOR)
        txt_sub = FONT_SUBTITLE.render("[ EL ATAQUE DEL BUG ANIMADO ]", True, GOLD_COLOR)
        
        screen.blit(txt_main, (SCREEN_WIDTH // 2 - txt_main.get_width() // 2, 150))
        screen.blit(txt_sub, (SCREEN_WIDTH // 2 - txt_sub.get_width() // 2, 220))
        
        # Elemento estético de interfaz 
        pygame.draw.line(screen, ACCENT_COLOR, (SCREEN_WIDTH // 2 - 250, 265), (SCREEN_WIDTH // 2 + 250, 265), 2)
        
        self.dibujar_bug_procedural(screen, SCREEN_WIDTH // 2 - 45, 320)
        self.btn_iniciar_juego.dibujar(screen)

    def dibujar_todo(self):
        if self.estado == "INICIO":
            self.dibujar_pantalla_inicio()
            return

        self.dibujar_fondo_cyber(screen)

        # Cabecera de la terminal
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
        
        # Efecto resplandor en pantalla final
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


def main():
    inicializar_recursos()
    reloj = pygame.time.Clock()
    juego = Juego()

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

        # Actualizar efectos Hover de manera activa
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
        reloj.tick(30)

if __name__ == "__main__":
    main()