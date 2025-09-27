from tkinter import *

root = Tk()
root.geometry('600x600')
root.configure(bg="lightblue")

label = Label(root,text="What is your name?",font=("Ariel",28))
label.pack(pady=10)

btn = Button(root,text= "Click me!",bd="10",background="blue",command=root.destroy)
btn.pack(side="top")

Username = Entry(root,width=50).place(x=200,y=200)
#InputBox.pack()



root.mainloop()


















