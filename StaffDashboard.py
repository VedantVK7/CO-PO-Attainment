from tkinter import messagebox
import mysql.connector as mc
from customtkinter import *
import CreateTemplate as CT
from ReadTemplate import ReadTemplate as RT
import GetValues as Gv
import attainment as at
import logging as log


class StaffDashboard:
    window = ''

    def __init__(self, staff_username):
        self.conn = mc.connect(host='localhost', user='root', password='manager', database='sesp')
        self.cur = self.conn.cursor()
        self.staff_username = staff_username
        self.cur.execute(f'select program_code,staff_name from all_staffs where staff_username = "{staff_username}"')
        res = self.cur.fetchall()
        self.program_code = res[0][0]
        self.staff_name = res[0][1]
        log.basicConfig(filename='logs.log',
                    filemode='a',
                    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    level=log.NOTSET)

    def entry_stud(self, course_code, staff_uname, info_dict):
        def import_excel():
            CT.students_entry(course_code, staff_uname, info_dict)
            pass

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if not RT.read_students(course_code, staff_uname, info_dict):
                return
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of students list',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def entry_marks(self, course_code, staff_uname, info_dict):
        def import_excel():
            CT.marks_entry(course_code, staff_uname, info_dict)
            pass

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if not RT.read_marks(course_code, staff_uname, info_dict):
                return
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        values = Gv.get_sub_details(course_code, staff_uname)
        try:
            self.cur.execute(
                f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            log.exception(e)
            print(e,91)
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of marks', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)

    def entry_class_test_1(self, course_code, staff_uname, info_dict):
        def import_excel():
            if values['exam_type'] != 'Online':
                CT.class_test_1(course_code, staff_uname, info_dict)
            else:
                CT.online_class_test_1(course_code, staff_uname, info_dict)

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if values['exam_type'] != 'Online':
                if not RT.read_class_test_1(course_code, staff_uname, info_dict):
                    return
            else:
                if not RT.read_online_class_test_1(course_code, staff_uname, info_dict):
                    return

            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        values = Gv.get_sub_details(course_code, staff_uname)
        try:
            self.cur.execute(
                f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            log.exception(e)
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of CT1 marks',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def entry_class_test_2(self, course_code, staff_uname, info_dict):
        def import_excel():
            if values['exam_type'] != 'Online':
                CT.class_test_2(course_code, staff_uname, info_dict)
            else:
                CT.online_class_test_2(course_code, staff_uname, info_dict)

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if values['exam_type'] != 'Online':
                if not RT.read_class_test_2(course_code, staff_uname, info_dict):
                    return
            else:
                if not RT.read_online_class_test_2(course_code, staff_uname, info_dict):
                    return
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        values = Gv.get_sub_details(course_code, staff_uname)
        try:
            self.cur.execute(
                f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            log.exception(e)
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of CT2 marks',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def entry_extra_test(self, course_code, staff_uname, info_dict):
        def import_excel():
            if values['exam_type'] != 'Online':
                CT.extra_test(course_code, staff_uname, info_dict)
            else:
                CT.online_extra_test(course_code, staff_uname, info_dict)

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if values['exam_type'] != 'Online':
                if not RT.read_extra_test(course_code, staff_uname, info_dict):
                    return
            else:
                if not RT.read_online_extra_test(course_code, staff_uname, info_dict):
                    return
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        values = Gv.get_sub_details(course_code, staff_uname)
        try:
            self.cur.execute(
                f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            log.exception(e)
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of marks of extra test',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def entry_course_exit(self, course_code, staff_uname, info_dict):
        def import_excel():
            CT.course_exit_survey(course_code, staff_uname, info_dict)
            pass

        def export_excel():
            if not messagebox.askyesno("Warning",
                                       'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            if not RT.read_course_exit(course_code, staff_uname, info_dict):
                return
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        values = Gv.get_sub_details(course_code, staff_uname)
        try:
            self.cur.execute(
                f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            log.exception(e)
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file of course exit survey',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                               font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                               font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def map_co_po(self,course_code,staff_uname):
        values = Gv.get_sub_details(course_code,staff_uname)
        course_abbr = values['course_abbr']
        if not course_abbr:
            messagebox.showwarning("error", "Enter all fields")
            return

        self.cur.execute(
            f'select course_code from course_details_{self.program_code} where course_abbr = "{course_abbr}"')
        course_code = self.cur.fetchall()[0][0]

        def import_excel():
            CT.co_po_mapping(course_code, self.program_code)
            pass

        def export_excel():
            if not messagebox.askyesno("Warning",
                                        'If any old data is present, It will be overwritten\nDo you want to proceed ?'):
                return
            RT.read_co_po_mapping(course_code, self.program_code)
            messagebox.showinfo("Success", "Data Inserted Successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.showStaffDashboard(self.window)
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Download and upload the Excel file', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)

        btn_import = CTkButton(buttons_frame, text='Download Blank Template', command=import_excel, height=100,
                                font=('arial', 20))
        btn_import.grid(row=0, column=1, padx=10, pady=30)
        btn_export = CTkButton(buttons_frame, text='Upload Filled Template', command=export_excel, height=100,
                                font=('arial', 20))
        btn_export.grid(row=0, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass
        

    def fill_subject_data(self, btn_info):
        info_dict = {"course_abbr": btn_info[0], "academic_year": btn_info[1], "scheme": btn_info[2],
                     "examination": btn_info[3]}

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window,
                          text=f'Entry data of {info_dict["course_abbr"]} {info_dict["academic_year"]} {info_dict["scheme"]} {info_dict["examination"]}',
                          font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)

        self.cur.execute(
            f'select course_code from course_details_{self.program_code} where course_abbr = "{info_dict["course_abbr"]}"')
        course_code = self.cur.fetchall()[0][0]

        buttons_frame = CTkFrame(self.window)

        btn_students = CTkButton(buttons_frame, text='  Students List Entry   ',
                                 command=lambda: self.entry_stud(course_code, self.staff_username, info_dict),
                                 height=100, font=('arial', 20))
        btn_students.grid(row=0, column=0, padx=(20, 10), pady=30)
        btn_marks = CTkButton(buttons_frame, text='Entry student marks',
                              command=lambda: self.entry_marks(course_code, self.staff_username, info_dict), height=100,
                              font=('arial', 20))
        btn_marks.grid(row=0, column=1, padx=10, pady=30)

        values = Gv.get_sub_details(course_code, self.staff_username)
        sub_type = values['course_type']
        if sub_type['class_test']:
            btn_class_test_1 = CTkButton(buttons_frame, text='Entry CT1 marks',
                                         command=lambda: self.entry_class_test_1(course_code, self.staff_username,
                                                                                 info_dict), height=100,
                                         font=('arial', 20))
            btn_class_test_1.grid(row=0, column=2, padx=10, pady=30)
            btn_class_test_2 = CTkButton(buttons_frame, text='Entry  CT2 marks',
                                         command=lambda: self.entry_class_test_2(course_code, self.staff_username,
                                                                                 info_dict), height=100,
                                         font=('arial', 20))
            btn_class_test_2.grid(row=0, column=3, padx=(10, 20), pady=30)
        if sub_type['extra_test']:
            btn_extra_test = CTkButton(buttons_frame, text='Entry extra test marks',
                                       command=lambda: self.entry_extra_test(course_code, self.staff_username,
                                                                             info_dict),
                                       height=100, font=('arial', 20))
            btn_extra_test.grid(row=1, column=0, padx=(20, 10), pady=30)
        btn_course_exit = CTkButton(buttons_frame, text='Course Exit Survey',
                                    command=lambda: self.entry_course_exit(course_code, self.staff_username, info_dict),
                                    height=100, font=('arial', 20))
        btn_course_exit.grid(row=1, column=1, padx=10, pady=30)
        btn_map_co_po = CTkButton(buttons_frame, text='CO-PO Mapping', command=lambda: self.map_co_po(course_code,self.staff_username), height=100,
                                  font=('arial', 20))
        btn_map_co_po.grid(row=1, column=2, padx=10, pady=30)

        buttons_frame.place(relx=.5, rely=.5, anchor=CENTER)
        return

    def go_back_dashboard(self):
        if not messagebox.askyesno("Warning", "Are you sure want to go back ??"):
            return
        for widget in self.window.winfo_children():
            widget.destroy()
        self.conn.rollback()
        self.showStaffDashboard(self.window)

    def showStaffDashboard(self, win):
        self.window = win

        lbl_welcome = CTkLabel(self.window, text=f'Welcome {self.staff_name}\nAttainment', font=('comic sans ms', 30))
        lbl_welcome.place(relx=0.61, rely=0.02, anchor=N)

        screen_height = self.window.winfo_screenheight()
        screen_width = self.window.winfo_screenwidth()

        sub_buttons_frame = CTkScrollableFrame(self.window, width=screen_width * 0.74,
                                               height=screen_height - (screen_height * 0.28))
        sub_buttons_frame.place(relx=0.24, rely=0.18)

        nav_frame = CTkScrollableFrame(self.window, width=screen_width * 0.22,
                                       height=screen_height - (screen_height * 0.1))
        nav_frame.place(relx=0)

        frame_width = screen_width * 0.23
        courses_lbl = CTkLabel(nav_frame, text='Assigned Courses\n\nFill Data', font=('comic sans ms', 20))
        courses_lbl.grid(row=0, column=0, padx=(0,0), pady=20)
        query = f'select course_abbr,course_name,academic_year,scheme,examination from `assigned_staffs_{self.program_code}` where staff_name = "{self.staff_name}"'

        try:
            self.cur.execute(query)
        except Exception as e:
            log.exception(e)
            messagebox.showwarning("Error", "No subjects assigned yet to the staff or staff not created")
            exit()
        res = self.cur.fetchall()

        if len(res) == 0:
            messagebox.showwarning("Error", "No subjects assigned yet to the staff or staff not created")
            exit()

        res.reverse()
        count = 0
        btn_arr = []
        btn_info_arr = []

        for i in range(len(res)):
            count += 1
            text = res[i][0] + " " + res[i][2] + " " + res[i][3] + " " + res[i][4]
            btn_info_arr.append([res[i][0], res[i][2], res[i][3], res[i][4]])
            btn = CTkButton(nav_frame, text=text, command=lambda j=btn_info_arr[i]: self.fill_subject_data(j),
                            border_color='#008DDA', border_width=2, width=200, height=40, corner_radius=21,
                            fg_color='#41C9E2', font=('', 13),
                            text_color='#505050', hover_color='#ACE2E1')
            btn_arr.append(btn)
            btn_arr[i].grid(row=1 + count, column=0, padx=(frame_width-200)//2, pady=20)

        frame_width = (screen_width * 0.75)
        row_num = 0
        col_num = 0
        limit = frame_width // 320


        colors = [['#A8CD9F', '#58A399', '#505050', '#FFFDCB'], ['#FFB38E', '#FF8E8F', '#505050', '#FFFDCB']]
        for i in range(len(res)):
            pad_left = 10
            pad_right = 10
            if col_num == limit:
                col_num = 0
                row_num += 1

            if col_num == 0:
                pad_left = (frame_width - (limit * 320)) // 2
            elif col_num == limit-1:
                pad_right = (frame_width - (limit * 320)) // 2

            text = res[i][0] + " " + res[i][2] + " " + res[i][3] + " " + res[i][4]
            btn = CTkButton(sub_buttons_frame, text=text,
                            command=lambda j=btn_info_arr[i]: at.show_subject_data(j, self.program_code, self.window,
                                                                                   self),
                            border_width=2, width=300, height=250, fg_color=colors[i % 2][0], font=('', 20), anchor=N,
                            border_spacing=20, hover_color=colors[i % 2][1], text_color=colors[i % 2][2],
                            border_color=colors[i % 2][3])
            btn.grid(row=row_num, column=col_num, padx=(pad_left,pad_right), pady=10)
            col_num += 1
        return