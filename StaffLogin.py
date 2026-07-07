from tkinter import *
from tkinter import messagebox
import mysql.connector as mc
from customtkinter import *
import StaffDashboard
import logging as log


class StaffLogin:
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
            messagebox.showerror('Error', 'Database is offline or Cannot connect database')
            log.exception(e)
            return
        log.info('Connection success' + str(mydb.connection_id))

        cur = mydb.cursor()
        cur.execute('select staff_username,staff_password,staff_name from all_staffs')
        res = cur.fetchall()
        valid = False
        staff_name = ''
        staff_uname = ''
        for row in res:
            if row[0] == uname and row[1] == passw:
                valid = True
                staff_uname = row[0]
                staff_name = row[2]
                break
        if valid:
            messagebox.showinfo(title=f'welcome {staff_uname}', message='Login Success')
            for widget in self.window.winfo_children():
                widget.destroy()
            StaffDashboard.StaffDashboard(staff_uname).showStaffDashboard(self.window)
        else:
            messagebox.showerror(title="Error", message="Invalid username or password")
        return

    def staff_login_frame(self, win) -> Frame:
        self.window = win
        staff_frame = CTkFrame(win, width=390, height=400)
        staff_frame.place(relx=.5, rely=.5, anchor=CENTER)
        uname_lbl = CTkLabel(staff_frame, text='Username', font=('', 20), padx=10, pady=10)
        uname_lbl.place(x=30, y=90)

        self.uname_field = CTkEntry(staff_frame, width=180, height=20, font=('', 20), placeholder_text='Staff Username')
        self.uname_field.place(x=175, y=95)

        pass_lbl = CTkLabel(staff_frame, text='Password', font=('', 20), padx=10, pady=10)
        pass_lbl.place(x=30, y=175)

        self.pass_field = CTkEntry(staff_frame, width=180, height=20, font=('', 20), show='*')
        self.pass_field.bind('<Return>', self.validate)
        self.pass_field.place(x=175, y=180)

        submit_btn = CTkButton(staff_frame, text='Login', width=100, height=40, font=('', 20),
                               command=lambda: self.validate(1))
        submit_btn.place(x=160, y=300)

        return staff_frame
