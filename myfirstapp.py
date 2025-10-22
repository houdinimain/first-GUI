from tkinter import *
#we are importing tkinter which is pythons graphical user interface

window = Tk()
#this will create the window 

window.title("My first app")
#this will be the title of the window 
window.geometry("400x600")
#this is the x and y axis of the window(size)

heading = Label(window,text ="Welcome to my school",bg = "blue",font = ("arial",18))
name = Label(window,text = "what is your name", bg = "red",font = ("arial",10))
name.place(x = 100,y = 200)
heading.place(x = 150,y = 100)

name_entry = Entry(window,width = 30)
name_entry.place(x = 210, y = 200 )

submit_button = Button(window,text = "submit")
submit_button.place(x = 150, y = 240 )




window.mainloop()
#this will make the output window stay on the screen