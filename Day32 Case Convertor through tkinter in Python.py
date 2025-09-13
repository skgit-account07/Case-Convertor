#Case Convertor through tkinter in Python
print("Case Convertor through TKinter in Python")
print(" ")
print(" ")

from tkinter import *

root=Tk()
root.geometry('600x600')

result=StringVar()
result2=StringVar()
result3=StringVar()
result4=StringVar()


#Functions
def uppercase():
    var1=entry.get()
    res1=var1.upper()
    result.set(res1)
def lowercase():
    var2=entry.get()
    res2=var2.lower()
    result.set(res2)    
def swapcase():
    var3=entry.get()
    res3=var3.swapcase()
    result.set(res3)
def titlecase():
    var4=entry.get()
    res4=var4.title()
    result.set(res4)

f1=Frame(root, bg='red')
f1.pack(fill='x', side='top')

a=Label(f1, text="CASE CONVERTOR",bg='red', fg="yellow", font="bold 24")
a.pack()

f2=Frame(root, bg='purple')
f2.pack(fill='x', side='top', pady=10)

f4=Frame(root, bg='skyblue')
f4.pack(fill='x',side='top', pady=10)

f3=Frame(root, bg="lightgreen")
f3.pack(fill='x', side='top', pady=20)

#Input of text
L1=Label(f2, text="Enter Text:", bg='pink', fg='black', font='bold', padx=10)
L1.pack(fill='y', side='left')
entry=Entry(f2, textvariable=L1, bg='lightgray')
entry.pack(fill='y', side='left')

#Buttons
b1=Button(f4, text="Upper Case", bg="teal", fg='white',command=uppercase, font="bold", pady=1)
b1.pack(side='left', padx=5)
b2=Button(f4, text="Lower Case", bg="teal", fg='white',command=lowercase, font="bold", pady=1)
b2.pack(side='left', padx=5)
b3=Button(f4, text="Swap Case", bg="teal", fg='white',command=swapcase, font="bold", pady=1)
b3.pack(side='left', padx=5)
b4=Button(f4, text="Title Conversion", bg="teal", fg='white',command=titlecase, font="bold", pady=1)
b4.pack(side='left', padx=5)

#Output Area
L2=Label(f3, text="After Conversion:", bg='lightgreen', fg='black', font='bold')
L2.pack(side='left')
display=Entry(f3, textvariable=result, bg='white')
display.pack(fill='y', side='left')

root.mainloop()
