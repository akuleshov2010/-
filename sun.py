import turtle as t
points = [(0,0)]
t.title("beautiful sun")
t.speed(0.001)
t.bgcolor("cyan")
r,g,b = 255,255,0
fill_color = "#ffd166"
t.fillcolor(fill_color)
t.begin_fill()

for i in range(255*2):
    t.colormode(255)
    t.fd(i)
    t.rt(100)
    t.pencolor(r,g,b)
for x, y in points[1:]:
    t.goto(x, y)
t.goto(points[0])
t.end_fill()
t.done()