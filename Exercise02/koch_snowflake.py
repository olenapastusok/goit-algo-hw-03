import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_snowflake(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    
    # Розрахунок початкової позиції для кращого центрування
    # Зміщуємо черепашку до лівого нижнього кута
    t.penup()
    t.goto(-size / 2, size * (3**0.5) / 6) # Використовуємо висоту рівностороннього трикутника
    t.pendown()
    t.color("blue")
    t.shape("turtle")

    # Малювання Сніжинки Коха (3 сторони)
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120) 

    window.mainloop()

try:
    order = int(input("Введіть порядок Сніжинки Коха (не від'ємне ціле число): "))
    if order < 0:
        raise ValueError
except ValueError:
    print("Будь ласка, введіть дійсне не від'ємне ціле число.")
draw_koch_snowflake(order)