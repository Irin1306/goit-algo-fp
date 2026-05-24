import turtle

# Налаштування екрану
screen = turtle.Screen()
screen.bgcolor("white")
# screen.exitonclick()  
 
t = turtle.Turtle()
t.speed(0)   
t.left(90)  # початковий напрямок вгору
t.penup()
t.goto(0, -250)
t.pendown()
t.color("red")
 

def draw_tree(length, level):
    if level == 0: 
        return

    # малюємо стовбур
    t.forward(length)

    # права гілка
    t.right(30)
    draw_tree(length * 0.7, level - 1)
    t.left(30)

    # ліва гілка
    t.left(30)
    draw_tree(length * 0.7, level - 1)
    t.right(30)

    # повернення назад
    t.backward(length)    

    
if __name__ == "__main__": 
    # Ввід користувача
    try:
        level = int(input("Введіть рівень рекурсії (наприклад 4–8): "))
    except ValueError:
        level = 7
        print("Некоректне значення, встановлено рівень 7")

    draw_tree(120, level)

    turtle.done()

     
