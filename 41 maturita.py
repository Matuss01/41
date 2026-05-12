import tkinter as tk

win = tk.Tk()
win.title("Výber jedla")

canvas = tk.Canvas(win, width=420, height=200, bg="white")
canvas.pack()

farby = ["green", "red", "blue", "orange"]
skratky = ["z", "c", "m", "o"]

x, y, vel = 10, 100, 100

canvas.create_text(210, 40,text="VÝBER JEDLA",fill="red",font=("Arial", 20, "bold"))

subor = open("vyber_jedla.txt", "w")
subor.close()

def vykresli():
    for i in range(len(farby)):
        canvas.create_rectangle(x + i * vel,y,x + i * vel + vel - 5,y + vel - 5,fill=farby[i],outline="")

def check(event):
    if y < event.y < y + vel:
        poradie = (event.x - x) // vel
        if 0 <= poradie < len(farby):
            print("Vybrané jedlo:", poradie)
            student = entry1.get()
            if student != "":
                subor = open("vyber_jedla.txt", "a")
                subor.write(student + " " + skratky[poradie] + "\n")
                subor.close()

vykresli()
canvas.bind("<Button-1>", check)
label1 = tk.Label(win, text="Kód študenta:")
label1.pack()
entry1 = tk.Entry(win)
entry1.pack()

win.mainloop()