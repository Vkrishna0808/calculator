from tkinter import *
root=Tk()
root.title("Calculator")
root.resizable(False,False)
e=Entry(root,width=20,borderwidth=5,bg="grey",fg="#FFFFFF",font=("caliber",14,"bold"))
e.grid(row=0,column=0,columnspan=4,sticky="we")
#made f_num as global so that it can be used in result function also
#made math as global so that it can assigned in particular operational function and to be used in result function
def click(number):
    curr=e.get()
    e.delete(0,END)
    e.insert(0,str(curr)+str(number))
def add():
    first_number=e.get()
    global f_num
    global math
    math="add"
    f_num=int(first_number)
    e.delete(0,END)
def sub():
    first_number=e.get()
    global f_num
    global math
    math="sub"
    f_num=int(first_number)
    e.delete(0,END)
def mul():
    first_number=e.get()
    global f_num
    global math
    math="mul"
    f_num=int(first_number)
    e.delete(0,END)
def div():
    first_number=e.get()
    global f_num
    global math
    math="div"
    f_num=int(first_number)
    e.delete(0,END)
def clear():
    e.delete(0,END)
def res():
    second_number=e.get()
    e.delete(0,END)
    if math=="add":
        e.insert(0,f_num+int(second_number))
    if math=="sub":
        e.insert(0,f_num-int(second_number))
    if math=="mul":
        e.insert(0,f_num*int(second_number))  
    if math=="div":
        e.insert(0,f_num/int(second_number))          
#created all buttons
button_0=Button(root,text="0",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(0))

button_1=Button(root,text="1",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(1))
button_2=Button(root,text="2",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(2))
button_3=Button(root,text="3",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(3))

button_4=Button(root,text="4",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(4))
button_5=Button(root,text="5",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(5))
button_6=Button(root,text="6",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(6))

button_7=Button(root,text="7",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(7))
button_8=Button(root,text="8",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(8))
button_9=Button(root,text="9",padx=40,pady=20,bg="#3A3A3A",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: click(9))

button_add=Button(root,text="+",padx=39,pady=20,bg="#2E2E2E",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: add())
button_sub=Button(root,text="-",padx=41,pady=20,bg="#2E2E2E",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: sub())
button_mul=Button(root,text="*",padx=40,pady=20,bg="#2E2E2E",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: mul())
button_div=Button(root,text="/",padx=41,pady=20,bg="#2E2E2E",fg="#FFFFFF",font=("caliber",14,"bold"),command=lambda: div())

button_result=Button(root,text="=",padx=40,pady=20,bg="#F28C28",fg="black",font=("caliber",14,"bold"),command=lambda: res())
button_clear=Button(root,text="Clr",padx=36,pady=22,bg="#F28C28",fg="#000000",font=("caliber",12,"bold"),command=lambda: clear())

#placing buttons in screen
'''
   |---------------|
   |SCREEN         |
   |---------------|
   | 7  8   9  clr |
   | 4  5   6   -  |
   | 1  2   3   *  |
   | 0  =   +   /  |
   |---------------|
   '''
button_0.grid(row=4,column=0)

button_1.grid(row=3,column=0)
button_2.grid(row=3,column=1)
button_3.grid(row=3,column=2)

button_4.grid(row=2,column=0)
button_5.grid(row=2,column=1)
button_6.grid(row=2,column=2)

button_7.grid(row=1,column=0)
button_8.grid(row=1,column=1)
button_9.grid(row=1,column=2)

button_add.grid(row=4,column=2)
button_sub.grid(row=2,column=3)
button_mul.grid(row=3,column=3)
button_div.grid(row=4,column=3)

button_result.grid(row=4,column=1)
button_clear.grid(row=1,column=3)
#aligning the screen to middle of the window
root.update()
w_w=root.winfo_width()
w_h=root.winfo_height()
s_w=root.winfo_screenwidth()
s_h=root.winfo_screenheight()
window_x=int((s_w/2)-(w_w/2))
window_y=int((s_h/2)-(w_h/2))
root.geometry(f"{w_w}x{w_h}+{window_x}+{window_y}")
root.mainloop()
root.mainloop()