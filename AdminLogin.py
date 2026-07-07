from tkinter import *
from tkinter import messagebox
import mysql.connector as mc
from customtkinter import *
import AdminDashboard
import logging as log


class AdminLogin:
    window = ''

    def __init__(self):
        self.pass_field = None
        self.uname_field = None
        log.basicConfig(filename='logs.log',
                        filemode='a',
                        format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S',
                        level=log.NOTSET)

    def validate(self, event):
        uname = self.uname_field.get()
        passw = self.pass_field.get()
        if uname == '' or passw == '':
            messagebox.showerror(title="Error", message="Enter both fields")
            return
        try:
            mydb = mc.connect(host='localhost', user='root', password='manager', database='sesp')
        except Exception as e:
            messagebox.showerror('Error','Database is offline or Cannot connect database')
            log.exception(e)
            return
        # print(mydb.connection_id)
        cur = mydb.cursor()
        cur.execute('select * from admins')
        res = cur.fetchall()
        # print(res)
        valid = False
        for row in res:
            if row[0] == uname and row[1] == passw:
                valid = True
                break
        if valid:
            messagebox.showinfo(title='welcome', message='Login Success')
            for widget in self.window.winfo_children():
                widget.destroy()
            AdminDashboard.AdminDashboard(uname).show_admin_dashboard(self.window)

        else:
            messagebox.showerror(title="Error", message="Invalid username or password")
        return

    def admin_login_frame(self, win) -> Frame:
        self.window = win
        admin_frame = CTkFrame(win, width=390, height=400)
        uname_lbl = CTkLabel(admin_frame, text='Username', font=('', 20), padx=10, pady=10)
        uname_lbl.place(x=30, y=90)

        self.uname_field = CTkEntry(admin_frame, width=180, height=20, font=('', 20), placeholder_text='Admin Username')
        self.uname_field.place(x=175, y=95)

        pass_lbl = CTkLabel(admin_frame, text='Password', font=('', 20), padx=10, pady=10)
        pass_lbl.place(x=30, y=175)

        self.pass_field = CTkEntry(admin_frame, width=180, height=20, font=('', 20), show='*')
        self.pass_field.bind('<Return>', self.validate)
        self.pass_field.place(x=175, y=180)

        submit_btn = CTkButton(admin_frame, text='Login', width=100, height=40, font=('', 20),
                               command=lambda: self.validate(1))
        submit_btn.place(x=160, y=300)
        return admin_frame
