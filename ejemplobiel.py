# Crear Classe A()
class PuntoTridimensional:
    # Definir variables (Coordenadas)
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    # Definir para hacer el print bonito
    def __str__(self):
        return f"PuntoTridimensional({self.x}, {self.y}, {self.z})"

# Creamos variable con datos utilizando la classe definida anteriormente
PuntoPrueba = PuntoTridimensional(5, 10, 2.5)
# Print de la variable
print (PuntoPrueba)

# Observar coordenadas
print (PuntoPrueba.x) # Eje X (Horizontal)
print (PuntoPrueba.y) # Eje Y (Vertical)
print (PuntoPrueba.z) # Eje Z (Perpendicular)

# Crear Classe B()
class PixelRGB:
    # Definir variables (Colores)
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b
    
    # Definir para hacer el print bonito
    def __str__(self):
        return f"PixelRGB({self.r}, {self.g}, {self.b})"
    
# Creamos variable con datos utilizando la classe definida anteriormente
PixelColor = PixelRGB(100, 175, 255)
# Print de la variable
print (PixelColor)

# Observar colores
print (PixelColor.r) # Color R (Rojo)
print (PixelColor.g) # Color G (Verde)
print (PixelColor.b) # Color B (Azul)

# Crear Classe C()
class ImagenColor:
    # Definir variables (Eje X, Eje Y, Color)
    def __init__(self, Horizontal, Vertical, ColorInicial):
        self.Horizontal = Horizontal
        self.Vertical = Vertical
        # Matriz para formar la Imagen
        self.Imagen = [
            [PixelRGB(ColorInicial.r, ColorInicial.g, ColorInicial.b)
                for _ in range(Horizontal)]
                for _ in range(Vertical)
        ]

    # Definimos Crear Pixel
    def crear_pixel(self, x, y, Pixel):
        self.Imagen[y][x] = Pixel

    # Definimos el Obtener Pixel
    def obtener_pixel(self, x, y):
        return self.Imagen[y][x]

# Definimos variable color inicial (Classe PixelRGB)
Rojo = PixelRGB(255, 0, 0)
imagen = ImagenColor(3, 3, Rojo)
# Definimos variable Imagen (Classe ImagenColor)
imagen.crear_pixel(1, 1, Rojo)

print ("Pixel de la Imagen a Color")
print (imagen.obtener_pixel(1, 1))

# Crear Classe D()
class NumeroComplejo:
    # Definir variable (Numero Real, Numero Imaginario)
    def __init__(self, Real, Imag):
        self.Real = Real
        self.Imag = Imag

    # Definir para hacer el print del resultado
    def __str__(self):
        if self.Imag >= 0:
            return f"{self.Real} + {self.Imag}i"
        else:
            return f"{self.Real} - {-self.Imag}i"
        
    # Definimos para poder Sumar Numeros Complejos
    def Sumar(self, Otro):
        return NumeroComplejo(
            self.Real + Otro.Real,
            self.Imag + Otro.Imag
        )
    
    # Definimos para poder Restar Numeros Complejos
    def Restar(self, Otro):
        return NumeroComplejo(
            self.Real - Otro.Real,
            self.Imag - Otro.Imag
        )
        
# Creamos variable para mostrar el numero complejo
NC1 = NumeroComplejo(3, 2)
NC2 = NumeroComplejo(15, -5)

# Imprimimos las variables creadas
print ("Numero Complejos")
print (NC1)
print (NC2)

# Pruebas suma
print ("Pruebas sumas")
NCSuma = NC1.Sumar(NC2)
print (NCSuma)

# Pruebas resta
print ("Pruebas restas")
NCRestar = NC1.Restar(NC2)
print (NCRestar)

# Crear Classe E()
class Fecha:
    # Definim las variables de la nostra classe (Dia, Mes, Any)
    def __init__(self, Dia, Mes, Any):
        self.Dia = Dia
        self.Mes = Mes
        self.Any = Any

    def __str__(self):
        return f"Data: ({self.Dia}, {self.Mes}, {self.Any})"

# Creem variable amb data de Naixement de exemple (Biel)
Biel = Fecha(2, 9, 2006)

# Imprimim la variable
print ("Classe Fecha")
print (Biel)

# Crear classe F()
class Persona:
    # Definim las variables de la classe (Nombre, Fecha, Telefono)
    def __init__(self, Nombre, Fecha, Telefono):
        self.Nombre = Nombre
        self.Fecha = Fecha
        self.Telefono = Telefono

    def __str__(self):
        return f"Persona: ({self.Nombre}, {self.Fecha}, {self.Telefono})"
    
# Creem variable amb una persona que sere jo per el exemple
Biel_Sabate = Persona("Biel Sabate", Biel, 622478100)

# Imprimim Persona
print ("Classe Persona")
print (Biel_Sabate)

# Crear classe G()
class Agenda:
    # Definim las variables de la classe (Agenda)
    def __init__(self):
        self.personas = []
    
    def AddPersona(self, persona):
        self.personas.append(persona)

    def VerLista(self):
        for persona in self.personas:
            print (persona)

# Creamos una persona nueva para comprobar que la lista funciona
Jan = Fecha(28, 4, 2006)
Jan_Sanchez = Persona("Jan Sanchez", Jan, 699167985)

# Probamos la classe
agenda = Agenda()
agenda.AddPersona(Biel_Sabate)
agenda.AddPersona(Jan_Sanchez)

print ("Agenda:")
agenda.VerLista()

# RESPOSTA PREGUNTA
# Utilitzem els homogenis quan tots els elements son del mateix tipus
# Utilitzem els heterogenis quan els elements tenen tipus diversos

# CASSOS
# Homogenis: Coordenades, Operacions matematiques simples
# Heterogenis: Un punt tridimensional com Objecte, Una persona amb diferent tipus de dades