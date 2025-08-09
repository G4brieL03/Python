#Biblioteca = turtle

#Tkinter
#Customtkinter + moderno
#Streamlit => WEB

import turtle

tela = turtle.Screen()
tela.title("Meu primeiro python com tela")
tela.setup(width=1000, height=800)
tela.bgcolor("black")

tiburcio = turtle.Turtle()
tiburcio.shape("turtle")

tiburcio.forward(50)
tiburcio.left(180)
tiburcio.forward(100)
tiburcio.left(90)
tiburcio.forward(100)
tiburcio.left(90)
tiburcio.forward(100)
tiburcio.left(90)
tiburcio.forward(40)
tiburcio.left(90)
tiburcio.forward(35)
tiburcio.left(180)
tiburcio.forward(40)



# Mantém a tela aberta até que seja clicada
#tela.exitonclick()
tela.mainloop()