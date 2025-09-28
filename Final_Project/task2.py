import turtle
import math

# Малюємо квадрат
def draw_square(t, size):
    for _ in range(4):
        t.forward(size)
        t.left(90)

def pythagoras_tree(t, size, depth):
    if depth == 0:
        draw_square(t, size)
        return

    # Малюємо стартовий квадрат
    for _ in range(4):
        t.forward(size)
        t.left(90)

    # Позиціювання для лівого квадрата
    t.forward(size)
    t.left(45)
    new_size = size * math.sqrt(2) / 2
    pythagoras_tree(t, new_size, depth - 1)
    t.right(45)
    t.backward(size)

    # Позиціювання для правого квадрата
    t.forward(size)
    t.right(45)
    pythagoras_tree(t, new_size, depth - 1)
    t.left(45)
    t.backward(size)

def main():
    try:
        depth = int(input("Введіть глибину рекурсії (0-8 рекомендовано, Enter=6): ") or "6")
    except Exception:
        depth = 6

    screen = turtle.Screen()
    screen.setup(800, 800)
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.up()
    t.goto(0, 0) 
    t.down()

    pythagoras_tree(t, 100, depth)
    screen.mainloop()

if __name__ == "__main__":
    main()