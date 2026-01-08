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
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.imatge = []
        for f in range(0,self.x):
            fila = []
            for c in range(0,self.y):
                fila.append(RGB(255,255,255))
            self.imatge.append(fila)

    def __str__(self):
        resultado = ""
        for f in range (0,self.x):
            resultado +=  str(f) + ": "
            for c in range (0, self.y):
                resultado += str(self.imatge[f][c]) + " "
            resultado += "\n"
        return resultado
colomagen = imagen_color(10,10)

print(colomagen)




