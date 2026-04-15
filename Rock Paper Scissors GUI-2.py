from tkinter import *
import random

root=Tk()
root.title("Rock Paper Scissor Game")
root.configure(bg="light green")
root.geometry("400x500")

choices=["Rock","Paper","Scissors"]

user_label=Label(root, text="Your choice:", font=("Arial", 14))
user_label.place(x=35, y=45)

computer_label=Label(root,text="Computer choice:", font=("Arial", 14))
computer_label.place(x=35, y=85)

result_label=Label(root, text="Result:", font=("Arial", 16))
result_label.place(x=35,y=398)

def play(user_choice):
    computer=random.choice(choices)
    user_label.configure(text="Your choice:"+ user_choice)
    computer_label.configure(text="Computer choice:"+ computer)

    if user_choice==computer:
        result="Draw"
    elif (user_choice=="Rock" and computer=="Scissors")or(user_choice=="Paper" and computer=="Rock")or(user_choice=="Scissors" and computer=="Paper"):
        result="You Win!"
    else:
        result="Computer Wins!"
    result_label.configure(text="Result:"+result)
def reset():
    user_label.configure(text="Your choice:")
    computer_label.configure(text="Computer choice:")
    result_label.configure(text="Result:")

Button(root, text="Rock",width=10, command=lambda:play("Rock"), bg="blue", fg="white").place(x=160,y=165)
Button(root, text="Paper",width=10, command=lambda:play("Paper"), bg="blue", fg="white").place(x=160,y=200)
Button(root, text="Scissors",width=10, command=lambda:play("Scissors"), bg="blue", fg="white").place(x=160,y=235)

Button(root, text="Reset", command="reset", bg="red", fg="white").place(x=180,y=300)
    
root.mainloop()