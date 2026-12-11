from tkinter import *
from random import *


def click1():
    print("Кнопка 1 нажата!")
    text_mark.config(text="Кнопка нажата!", foreground="red")

def click2():
    print("Кнопка 2 нажата: сброс")
    text_mark.config(text="Text", background="black", foreground="white")

    window.config(background="black")
    window.geometry(f"800x600+{center_x}+{center_y}")

    bclick.config(background="white", foreground="black")
    breset.config(background="white", foreground="black")
    brandom.config(background="white", foreground="black")

    papyrus.config(background="black")

def click3():
    print("Кнопка 3 нажата: рандомайзер")
    text_mark.config(text=f"{randint(1, 200)}", background=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}",
                     foreground=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}")
    
    bclick.config(background=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}",
                  foreground=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}")
    breset.config(background=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}",
                  foreground=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}")
    brandom.config(background=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}",
                  foreground=f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}")
    
    winbg = f"{choice(["black", "white", "blue", "red", "yellow", "green", "purple"])}"
    window.config(background=winbg)
    papyrus.config(background=winbg)

    if randint(1, 20) == 20:
        window.geometry(f"{randint(1, 2000)}x{randint(1, 2000)}")   #CHAOS, CHAOS!
    if randint(1, 20) == 20:
        window.geometry(f"{window.winfo_width()}x{window.winfo_height()}+{randint(0, window.winfo_screenwidth() - 25)}+{randint(0, window.winfo_screenheight() - 25)}")


window = Tk()
window.title("Random project")
center_x, center_y = (window.winfo_screenwidth() - 800) // 2, (window.winfo_screenheight() - 600) // 2
window.geometry(f"800x600+{center_x}+{center_y}")
window.config(background="black")
window.resizable(width=False, height=False)

text_mark = Label(window, text="Text", background="black", foreground="white", font=("Arial", 26), padx=20)
text_mark.pack(pady=40)

bclick = Button(window, text="Нажать", command=click1)
bclick.pack(pady=5)
breset = Button(window, text="Сброс", command=click2)
breset.pack(pady=5)
brandom = Button(window, text="Рандомайзер", command=click3)
brandom.pack(pady=5)

papyrus = Label(window, text="It's me, the Great Papyrys!", background="black", foreground="#ffd700",font=("Papyrus", 10), padx=10)     #NYEH HEH HEH!
papyrus.pack(pady=120)

window.mainloop()
