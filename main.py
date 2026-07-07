from customtkinter import *
from PIL import Image
import AdminLogin
import StaffLogin


def admin():
    tabFrame.place(relx=0.01, rely=0.05, anchor=NW)
    tab1.configure(state=DISABLED)
    tab2.configure(state=NORMAL)
    header_lbl.configure(text='Admin Login')
    header_lbl.place(relx=0.5, rely=0.02, anchor=N)
    global loginF
    global image_frame
    image_frame.destroy()
    loginF.destroy()
    loginF = adminLoginObj.admin_login_frame(window)
    loginF.place(relx=.5, rely=.5, anchor=CENTER)
    return


def staff():
    tabFrame.place(relx=0.01, rely=0.05, anchor=NW)
    tab2.configure(state=DISABLED)
    tab1.configure(state=NORMAL)
    header_lbl.configure(text='Staff Login')
    header_lbl.place(relx=0.5, rely=0.02, anchor=N)
    global loginF
    global image_frame
    image_frame.destroy()
    loginF.destroy()
    loginF = staffLoginObj.staff_login_frame(window)
    loginF.place(relx=.5, rely=.5, anchor=CENTER)
    return


window = CTk()
window.geometry('1080x720')
window.title("Attainment Calculator")
set_appearance_mode('system')
set_default_color_theme('green')

header_lbl = CTkLabel(window, text='Welcome', font=('comic sans ms', 30))
header_lbl.place(relx=0.5, rely=0.1, anchor=N)

image_frame = CTkFrame(window, width=200, height=200)
image_frame.place(relx=0.5, rely=0.2, anchor=N)
img = CTkImage(light_image=Image.open('SESP logo.jpg'), dark_image=Image.open('SESP logo.jpg'), size=(148, 118))
label = CTkLabel(image_frame, image=img)
label.pack()

tabFrame = CTkFrame(window)
tab1 = CTkButton(tabFrame, text='Admin Login', command=admin)
tab1.pack(padx=0, pady=6)
tab2 = CTkButton(tabFrame, text='Staff Login', command=staff)
tab2.pack(padx=0, pady=6)
tabFrame.place(relx=0.5, rely=0.5, anchor=CENTER)

adminLoginObj = AdminLogin.AdminLogin()
staffLoginObj = StaffLogin.StaffLogin()
loginF = CTkFrame(window, width=0, height=0)

window.after(0, lambda: window.state('normal'))
window.mainloop()
