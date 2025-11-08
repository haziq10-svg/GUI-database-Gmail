import mysql.connector
from tkinter import *
#make sure your row at database mySQL or etc like this |id - auto increment and primary key| |name| |email| |password|
root =Tk()

root.geometry('1000x1000') #size
root.configure(bg="#D0ECF0") #background
root.title('database') 

#tulisan means text , pwd means password , nama means name 
font_title = ("Helvetica", 15, "bold")
font_label = ("Helvetica", 12, "bold")

bg = '#D0ECF0'

# for title

tulisan1 =Label(root , text = "Welcome To Gmail" , font = font_title , bg = bg )
tulisan1.pack(pady = 5)

#for sign up
tulisan4 =Label(root , text = "Sign Up " , font = font_label , bg = bg)
tulisan4.pack(pady=2,)

tulisan2 = Label(root , text = "Enter Your Name " , font = font_label , bg = bg)
tulisan2.pack(pady=2 ,)

nama = Entry(root , width = 30 ,)
nama.get()
nama.pack(pady = 2 ,)

tulisan3= Label(root , text = "Enter Your Gmail " , font = font_label , bg = bg)
tulisan3.pack(pady=2)

email = Entry(root , width = 30 )
email.get()
email.pack(pady = 2 )

tulisan4= Label(root , text = "Enter Your Pasword " , font = font_label , bg = bg)
tulisan4.pack(pady=2  )

pwd= Entry(root , width = 30 ,  show='*')
pwd.get()
pwd.pack(pady = 2 )

def sum():
    nama.get()
    email.get()
    pwd.get()

#connect to database

    db = mysql.connector.connect(
        host = '', #enter your host , user , password , and database
        user = '',
        password = '',
        database = ''
    )
    cursor = db.cursor()
#check if email exist or not
    query = "SELECT * FROM pelanggan WHERE email = %s" #change 'pelanggan' with ur database table name
    values = (email.get(),)
    cursor.execute(query , values)
    result = cursor.fetchone()
#if email not exist , create the name , email and password to the database
    if result:
        ok.config(text = f'Email has been exist')
    else:
        query1 = "INSERT INTO pelanggan (nama , email , password) VALUES (%s,%s,%s)"
        values1 = (nama.get() , email.get() , pwd.get())
        cursor.execute(query1,values1)
        ok.config(text = f'Done ' + nama.get())
        db.commit()

    

    cursor.close()
    db.close()

ok =Label(root , text = '')
ok.pack(pady = 2, padx =5 )

butang = Button(root , text = "Sign Up" , command= sum)
butang.pack(pady=3 )

# for log in
tulisan5 = Label(root , text = "Log In" , font = font_label , bg=bg)
tulisan5.pack(pady= 2)

tulisan6 = Label(root ,text = "Enter Your Gmail" , font = font_label , bg =bg)
tulisan6.pack(pady=2)

gmail1 =Entry(root , width = 30)
gmail1.pack(pady=2)
gmail1.get()

tulisan7 = Label(root ,text = "Enter Your Password" , font = font_label , bg =bg)
tulisan7.pack(pady = 2)

pwd1 = Entry(root , width = 30)
pwd1.get()
pwd1.pack(pady = 2)

def log():

    gmail1.get()
    pwd1.get()

    db = mysql.connector.connect(
        host = '', #enter your host , user , password , and database
        user = '',
        password = '',
        database = ''
    )

    cursor = db.cursor()
    #check email and password true or not

    query  = "SELECT * FROM pelanggan WHERE email = %s AND password = %s"
    values = (gmail1.get(),pwd1.get())
    cursor.execute(query,values)
    result = cursor.fetchone()

    if result :
        ok1.config(text =f'Login') #if true
    else:
        ok1.config(text = f'Your Email Or Password doesnt match') #if false

    cursor.close()

ok1 = Label(root , text = '')
ok1.pack(pady = 2)

butang2 = Button(root , text ="Login" , command= log)
butang2.pack(pady =3)

tulisan8 = Label(root ,text = "Update Gmail" , font = font_label , bg =bg)
tulisan8.pack(pady = 2)

tulisan9 = Label(root ,text = "Enter Your Current Gmail" , font = font_label , bg =bg)
tulisan9.pack(pady = 2)

curr_email = Entry(root , width = 30)
curr_email.pack(pady =2)
curr_email.get()

tulisan10 = Label(root ,text = "Enter Your Password" , font = font_label , bg =bg)
tulisan10.pack(pady = 2)

pwd2 = Entry(root , width = 30)
pwd2.pack(pady =2)
pwd2.get()

tulisan11 = Label(root ,text = "Enter Your New Gmail" , font = font_label , bg =bg)
tulisan11.pack(pady = 2)

new_email = Entry(root , width = 30)
new_email.pack(pady =2)
new_email.get()



def upd():
    new_email.get()
    pwd.get()
    curr_email.get()

    db = mysql.connector.connect(
        host = '', #enter your host , user , password , and database
        user = '',
        password = '',
        database = ''
    )

    cursor =db.cursor()

    query = "SELECT * FROM pelanggan WHERE email = %s AND password = %s" #check if current email and password true or not
    values = (curr_email.get() , pwd2.get())
    cursor.execute(query,values)
    result = cursor.fetchone()

    if result:
        query1 = "UPDATE pelanggan SET email = %s WHERE email = %s" #if true then update
        values1 = (new_email.get() , curr_email.get())
        cursor.execute(query1,values1)
        ok2.config(text = f'Done Update')
        db.commit()
    else: #if not true cant update
        ok2.config(text = f'Your password/email was incorrect , Cant update')

    cursor.close()
    db.close()

ok2 = Label(root, text ='')
ok2.pack(pady =2)
    
butang3 = Button(root , text = 'Clike For Update' , command= upd)
butang3.pack(pady =2)





















    
        
    


root.mainloop()