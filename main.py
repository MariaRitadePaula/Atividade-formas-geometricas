import turtle 

t = turtle.Turtle()
t.speed(3) #velocidade moderada

#desenha triângulo equilátero
for triangulo in range(3):
    steps = 100
    angle = 120
    t.color('green')
    t.left(angle)
    t.fd(steps)

# Levanta a caneta para não desenhar enquanto se move
t.penup()
t.goto(100, -40)   # move a tartaruga para posição (100, -40) na tela  # move a tartaruga para posição (100, -40) na tela
t.pendown() # abaixa a caneta para começar a desenhar

# Desenha um quadrado
for quadrado in range(4):# repete 4 vezes, uma para cada lado
    steps = 90
    angle = 90
    t.color('red')
    t.left(angle)
    t.fd(steps)

# Levanta a caneta para mover a tartaruga sem desenhar
t.penup()
t.goto(0, 200) # posiciona a tartaruga em (0, 200)
t.pendown()

# Desenha um círculo aproximado com muitos pequenos passos
for Circulo in range(1000):# repete 1000 vezes para aproximar a curva
    steps = 0.5
    angle = 1
    t.color('blue')
    t.left(angle)
    t.fd(steps)

# Levanta a caneta para reposicionar sem desenhar
t.penup()
t.goto(80, 80) # move a tartaruga para (80, 80)
t.pendown() 

# Desenha um hexágono
for Hexagonoo in range(6): # repete 6 vezes, uma para cada lado
    steps = 100
    angle = 60
    t.color('black')
    t.left(angle)
    t.fd(steps)
