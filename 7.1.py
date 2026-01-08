class tres_dimensions():
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f"x={self.x},y={self.y},z={self.z}"

punto3d = tres_dimensions(10,5,-5)

print (punto3d)

class RGB():
    def __init__(self, r, g, b):
        if r < 0 or g < 0 or b < 0 or r > 255 or g > 255 or b > 255:
            raise ValueError("Els valors han de ser de 0 a 255.")
        self.R = r
        self.G = g
        self.B = b

    def __str__(self):
        return f"[{self.R},{self.G},{self.B}]"

morado = RGB(255,0,255)
print (morado)


class imagen_color():
    def __init__(self, x, y, color=None):
        self.x = x
        self.y = y
        self.imatge = []
        if color is None:
            color = RGB(0, 0, 0)

        if not isinstance(color, RGB):
            raise TypeError("El color debe ser un objeto de tipo RGB")
        for f in range(0,self.x):
            fila = []
            for c in range(0,self.y):
                fila.append(color)
            self.imatge.append(fila)

    def __str__(self):
        resultado = ""
        for f in range (0,self.x):
            resultado +=  str(f) + ": "
            for c in range (0, self.y):
                resultado += str(self.imatge[f][c]) + " "
            resultado += "\n"
        return resultado
colomagen = imagen_color(10,10, morado)
print(colomagen)

class numero_complexe():
    def __init__(self, r, i):
        self.r = r
        self.i = i

    def __str__(self):
        if self.i >= 0:
            return f"{self.r} + {self.i}i"
        else:
            return f"{self.r} - {-self.i}i"

z1 = numero_complexe(3, 4)
z2 = numero_complexe(5, -2)       
print(z1)
print(z2)

class data():
    def __init__(self, d, m, y):
        if m < 1 or m > 12:
            raise TypeError("Aquesta data no existeix")

        if d < 1:
            raise TypeError("Aquesta data no existeix")

        if m == 2:
            max_dies = 28
        elif m in (4, 6, 9, 11):
            max_dies = 30
        else:
            max_dies = 31

        if d > max_dies:
            raise TypeError("Aquesta data no existeix")

        self.d = d
        self.m = m
        self.y = y

    def __str__(self):
        return f"{self.d}/{self.m}/{self.y}"

    
naixement_ruben = data(6,8,2007)

print(naixement_ruben)

class persona():
    def __init__(self, nom, dat, tel):
        self.nom = nom
        self.dat = dat
        self.tel = tel

        if not isinstance(dat, data):
            raise TypeError("Aixo no és una data")
    def __str__(self):
        return f"Nom: {self.nom}, Data: {self.dat}, Telèfon: {self.tel}"

Ruben = persona("Ruben", naixement_ruben, 686046869)
print(Ruben)

