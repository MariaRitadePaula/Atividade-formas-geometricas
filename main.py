import turtle 

t = turtle.Turtle()
t.speed(3)


for triangulo in range(3):
    steps = 100
    angle = 120
    t.color('green')
    t.left(angle)
    t.fd(steps)

t.penup()
t.goto(100, -40)
t.pendown()

for quadrado in range(4):
    steps = 90
    angle = 90
    t.color('red')
    t.left(angle)
    t.fd(steps)

t.penup()
t.goto(0, 200)
t.pendown()

for Circulo in range(1000):
    steps = 0.5
    angle = 1
    t.color('blue')
    t.left(angle)
    t.fd(steps)

t.penup()
t.goto(80, 80)
t.pendown() 

for Hexagonoo in range(6):
    steps = 100
    angle = 60
    t.color('black')
    t.left(angle)
    t.fd(steps)
