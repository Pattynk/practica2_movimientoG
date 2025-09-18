#Práctica 2 Irma Rivera

import turtle as t


wn = t.Screen()
wn.listen()
wn.bgcolor("white")


t.penup() # Levantamos el lápiz antes de ubicar a la tortuga
t.goto(0, 0) # Ubica la posición donde la tortuga va a iniciar
t.setheading(0) # Coloca la dirección inicial hacia la derecha

t.begin_poly() # Marca la función de un registro de figura a dibujar

t.pencolor("blue") # Asignamos el color del lápiz
# Dibujamos la misma figura que en la práctica pasada, el cuadrado inicial
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)

# Terminamos de registrar el polígono de la figura a dibujar
t.end_poly()
t.goto(0, 0)

# Se registra el poly guardado como un elemento tipo "Shape" que se puede mover o manipular como completo
cuadrado = t.get_poly()
t.register_shape("mi_figura", cuadrado) 


# Aquí se crea otra figura pero esta vez con la forma "Shape" que guardamos anteriormente 
figura = t.Turtle()
figura.shape("mi_figura")
figura.color("blue")
figura.penup() #Se levanta el indicador de la tortuga para que no dibuje más
t.hideturtle() # Se oculta la tortuga para que solo se vea el shape

# Funciones para mover la figura por medio de coordenadas x, y 
def mover_izquierda():
    x = figura.xcor()
    figura.setx(x - 20)

def mover_derecha():
    x = figura.xcor()
    figura.setx(x + 20)

def mover_arriba():
    y = figura.ycor()
    figura.sety(y + 20)

def mover_abajo():
    y = figura.ycor()
    figura.sety(y - 20)


# Ejecución de funciones por medio del input de las teclase de flechas del teclado
wn.listen()
wn.onkey(mover_izquierda, "Left")
wn.onkey(mover_derecha, "Right")
wn.onkey(mover_arriba, "Up")
wn.onkey(mover_abajo, "Down")

# Mapeo de repetición para poder moverla como sea cuando sea
wn.mainloop()
