from tkinter import messagebox
import mysql.connector as mc
from customtkinter import *
import CreateTemplate as CT
import ReadTemplate as RT
import attainment as at
import logging as log


class AdminDashboard:
    window, conn, cur = '', '', ''
    course_code = ''
    program_code = ''
    num_co = 0
    num_pr = 0
    log.basicConfig(filename='logs.log',
                    filemode='a',
                    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    level=log.NOTSET)

    def __init__(self, admin_name):
        self.admin_name = admin_name
        self.conn = mc.connect(host='localhost', user='root', password='manager', database='sesp')
        self.cur = self.conn.cursor()
        self.cur.execute('SET autocommit=0')

        query = 'select program_code from admins where username = %s'
        val = [self.admin_name]
        self.cur.execute(query, val)
        res = self.cur.fetchall()
        self.program_code = res[0][0]

    def __del__(self):
        print('program exited')

    def add_staff(self):

        def submit(event):
            name = entry_name.get()
            username = entry_username.get()
            passwd = entry_password.get()
            cnfpasswd = entry_cnfpassword.get()

            # Validate if fields are not empty
            if not cnfpasswd or not passwd or not name or not username:
                messagebox.showwarning("Error", "Please fill in all fields")
            elif cnfpasswd != passwd:
                messagebox.showwarning("Error", "Both passwords should match")
            else:

                query = f'CREATE TABLE IF NOT EXISTS staffs_{self.program_code} ( staff_username varchar(50) NOT NULL, staff_password varchar(50) DEFAULT NULL, staff_name varchar(100) DEFAULT NULL,PRIMARY KEY (staff_username), UNIQUE KEY staff_password (staff_password))'
                self.cur.execute(query)
                query = f'insert into staffs_{self.program_code} (staff_username,staff_password,staff_name) values (%s,%s,%s)'

                val = [username, passwd, name]
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Please provide correct input. Staff already exists")
                    log.exception(e)
                    self.conn.rollback()
                    return
                query = 'insert into all_staffs values (%s,%s,%s,%s)'
                val.append(self.program_code)
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Invalid Username")
                    log.exception(e)
                    self.conn.rollback()
                    return
                self.conn.commit()
                messagebox.showinfo('Success', 'Staff added successfully')
                for widget in self.window.winfo_children():
                    widget.destroy()
                self.show_admin_dashboard(self.window)
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Add Staff', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        add_staff_form_frame = CTkFrame(self.window)

        label_name = CTkLabel(add_staff_form_frame, text="Name:", font=('TkDefaultFont', 23))
        label_name.grid(row=0, column=0, padx=18, pady=18)
        entry_name = CTkEntry(add_staff_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_name.grid(row=0, column=1, padx=18, pady=18)

        label_username = CTkLabel(add_staff_form_frame, text="Username:", font=('TkDefaultFont', 23))
        label_username.grid(row=1, column=0, padx=18, pady=18)
        entry_username = CTkEntry(add_staff_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_username.grid(row=1, column=1, padx=18, pady=18)

        label_password = CTkLabel(add_staff_form_frame, text="Password:", font=('TkDefaultFont', 23))
        label_password.grid(row=2, column=0, padx=18, pady=18)
        entry_password = CTkEntry(add_staff_form_frame, show="*", font=('TkDefaultFont', 23), width=250)
        entry_password.grid(row=2, column=1, padx=18, pady=18)

        label_cnfpassword = CTkLabel(add_staff_form_frame, text="Confirm Password:", font=('TkDefaultFont', 23))
        label_cnfpassword.grid(row=3, column=0, padx=18, pady=18)
        entry_cnfpassword = CTkEntry(add_staff_form_frame, show="*", font=('TkDefaultFont', 23), width=250)
        entry_cnfpassword.bind('<Return>', submit)
        entry_cnfpassword.grid(row=3, column=1, padx=18, pady=18)

        # Create and place submit button
        submit_button = CTkButton(add_staff_form_frame, text="Submit", font=('TkDefaultFont', 23),
                                  command=lambda: submit(1))
        submit_button.grid(row=4, column=0, columnspan=2, pady=18)

        add_staff_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def add_subject(self):
        def next_sub_details():
            # Retrieve values from entry fields and dropdowns
            self.course_code = entry_course_code.get()
            course_name = entry_course_name.get()
            course_abbr = entry_course_abbr.get()
            semester = semester_dropdown.get()
            program_code = self.program_code
            paper_code = entry_paper_code.get()
            scheme = scheme_dropdown.get()
            num_co = entry_num_co.get()
            num_practical = entry_num_practical.get()
            exam_type = exam_type_dropdown.get()

            # Validate if fields are not empty
            if not self.course_code or not exam_type or not course_name or not semester or not program_code or not paper_code or not scheme or not num_co or not num_practical:
                messagebox.showwarning("Error", "Please fill in all fields")
                return

            self.num_pr = int(num_practical)
            self.num_co = int(num_co)
            query = f'CREATE TABLE IF NOT EXISTS course_details_{self.program_code} (`course_code` varchar(10) NOT NULL,`course_name` varchar(100) NOT NULL,`course_abbr` varchar(10) NOT NULL,`semester` int(11) NOT NULL,`program_code` varchar(10) DEFAULT NULL,`paper_code` int(11) NOT NULL,`scheme` varchar(1) DEFAULT NULL,`no_of_co` int(11) NOT NULL,`no_of_practical` int(11) NOT NULL,`exam_type` varchar(15) DEFAULT NULL,PRIMARY KEY (`course_code`)) '
            try:
                self.cur.execute(query)
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'Unknown error occurred')
                self.conn.rollback()
                log.exception(e)
                return

            query = f'insert into course_details_{self.program_code} values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
            val = [self.course_code, course_name, course_abbr, semester, program_code, paper_code, scheme, self.num_co,
                   num_practical, exam_type]
            try:
                self.cur.execute(query, val)
            except Exception as e:
                messagebox.showerror("Error", "Please provide correct input")
                log.exception(e)
                self.conn.rollback()
                return
            self.add_sub_markings()

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        add_course_form_frame = CTkFrame(self.window)

        header = CTkLabel(self.window, text='Course Details', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        label_course_code = CTkLabel(add_course_form_frame, text="NBA Course Code:", font=('TkDefaultFont', 23))
        label_course_code.grid(row=0, column=0, padx=18, pady=12)
        entry_course_code = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_course_code.grid(row=0, column=1, padx=18, pady=12)

        label_course_name = CTkLabel(add_course_form_frame, text="Course Name:", font=('TkDefaultFont', 23))
        label_course_name.grid(row=1, column=0, padx=18, pady=13)
        entry_course_name = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_course_name.grid(row=1, column=1, padx=18, pady=13)

        label_course_abbr = CTkLabel(add_course_form_frame, text="Course Abbreviation:", font=('TkDefaultFont', 23))
        label_course_abbr.grid(row=2, column=0, padx=18, pady=13)
        entry_course_abbr = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_course_abbr.grid(row=2, column=1, padx=18, pady=13)

        label_semester = CTkLabel(add_course_form_frame, text="Semester:", font=('TkDefaultFont', 23))
        label_semester.grid(row=3, column=0, padx=18, pady=13)
        semester_dropdown = CTkComboBox(add_course_form_frame, state="readonly", values=['1', '2', '3', '4', '5', '6'],
                                        font=('TkDefaultFont', 23), width=250)
        semester_dropdown.grid(row=3, column=1, padx=18, pady=13)

        programs = []
        query = "SELECT program_code FROM programs"
        self.cur.execute(query)
        res = self.cur.fetchall()
        for row in res:
            programs.append(row[0])

        label_paper_code = CTkLabel(add_course_form_frame, text="MSBTE Paper Code:", font=('TkDefaultFont', 23))
        label_paper_code.grid(row=4, column=0, padx=18, pady=13)
        entry_paper_code = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_paper_code.grid(row=4, column=1, padx=18, pady=13)

        schemes = []
        query = "SELECT scheme FROM schemes"
        self.cur.execute(query)
        res = self.cur.fetchall()
        for row in res:
            schemes.append(row[0])

        label_scheme = CTkLabel(add_course_form_frame, text="Scheme:", font=('TkDefaultFont', 23))
        label_scheme.grid(row=5, column=0, padx=18, pady=13)
        scheme_dropdown = CTkComboBox(add_course_form_frame, state="readonly", values=schemes,
                                      font=('TkDefaultFont', 23), width=250)
        scheme_dropdown.grid(row=5, column=1, padx=18, pady=13)

        label_num_co = CTkLabel(add_course_form_frame, text="Number of CO:", font=('TkDefaultFont', 23))
        label_num_co.grid(row=6, column=0, padx=18, pady=13)
        entry_num_co = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23), width=250)
        entry_num_co.grid(row=6, column=1, padx=18, pady=13)

        label_num_practical = CTkLabel(add_course_form_frame, text="Number of Practical:", font=('TkDefaultFont', 23))
        label_num_practical.grid(row=7, column=0, padx=18, pady=13)
        entry_num_practical = CTkEntry(add_course_form_frame, font=('TkDefaultFont', 23),
                                       placeholder_text="Enter 0 if no practicals", width=250)
        entry_num_practical.grid(row=7, column=1, padx=18, pady=13)

        label_exam_type = CTkLabel(add_course_form_frame, text="Exam type:", font=('TkDefaultFont', 23))
        label_exam_type.grid(row=8, column=0, padx=18, pady=13)
        exam_type_dropdown = CTkComboBox(add_course_form_frame, state="readonly", values=["Offline", "Online"],
                                         font=('TkDefaultFont', 23), width=250)
        exam_type_dropdown.grid(row=8, column=1, padx=18, pady=13)

        # Create and place submit button
        submit_button = CTkButton(add_course_form_frame, text="Next", command=next_sub_details,
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=9, column=0, columnspan=2, pady=13)

        add_course_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def add_sub_markings(self):
        def submit_form():
            try:
                # Retrieve numeric values from entry fields
                ese_theory_marks = float(entry_ese_theory.get())
                ese_practical_marks = float(entry_ese_practical.get())
                internal_test_marks = float(entry_internal_test.get())
                term_work_marks = float(entry_term_work.get())
                extra_test_marks = float(entry_extra_test.get())
                micro_project_marks = float(entry_micro_project.get())
                mcq_assignments_marks = float(entry_mcq_assignments.get())

                query = f'CREATE TABLE IF NOT EXISTS course_markings_{self.program_code} (`course_code` varchar(10) PRIMARY KEY NOT NULL,`ese_th_marks` int(11) NOT NULL,`ese_pr_marks` int(11) NOT NULL,`term_work_marks` int(11) NOT NULL,`class_test_marks` int(11) NOT NULL,`extra_test_marks` int(11) NOT NULL,`MCQ_Ass_marks` int(11) NOT NULL,`micro_project_marks` int(11) NOT NULL)'
                try:
                    self.cur.execute(query)
                except mc.errors.ProgrammingError as e:
                    messagebox.showerror("Error", 'Unknown error occurred')
                    self.conn.rollback()
                    return

                query = f'insert into course_markings_{self.program_code} values (%s,%s,%s,%s,%s,%s,%s,%s)'

                val = [self.course_code, ese_theory_marks, ese_practical_marks, term_work_marks, internal_test_marks,
                       extra_test_marks, mcq_assignments_marks, micro_project_marks]
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Please provide correct input")
                    log.exception(e)
                    self.conn.rollback()
                    return
                self.get_co()
            except ValueError:
                messagebox.showwarning("Error", "Please enter valid numeric values in all fields")

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Course Markings', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        course_markings_form_frame = CTkFrame(self.window)

        label_ese = CTkLabel(course_markings_form_frame, text="ESE\n(put 0 if not applicable)", anchor=W,
                             font=('TkDefaultFont', 23))
        label_ese.grid(row=0, column=0, padx=18, pady=18, columnspan=2)

        # Create and place labels and entry fields for numeric input
        label_ese_theory = CTkLabel(course_markings_form_frame, text="ESE Theory Marks:", font=('TkDefaultFont', 23))
        label_ese_theory.grid(row=1, column=0, padx=18, pady=13)
        entry_ese_theory = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_ese_theory.grid(row=1, column=1, padx=18, pady=13)

        label_ese_practical = CTkLabel(course_markings_form_frame, text="ESE Practical Marks:",
                                       font=('TkDefaultFont', 23))
        label_ese_practical.grid(row=2, column=0, padx=18, pady=13)
        entry_ese_practical = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_ese_practical.grid(row=2, column=1, padx=18, pady=13)

        label_internal = CTkLabel(course_markings_form_frame, text="Internals\n(put 0 if not applicable)", anchor=W,
                                  font=('TkDefaultFont', 23))
        label_internal.grid(row=3, column=0, padx=18, pady=18, columnspan=2)

        label_internal_test = CTkLabel(course_markings_form_frame, text="Class Test Marks:", font=('TkDefaultFont', 23))
        label_internal_test.grid(row=4, column=0, padx=18, pady=13)
        entry_internal_test = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_internal_test.grid(row=4, column=1, padx=18, pady=13)

        label_term_work = CTkLabel(course_markings_form_frame, text="Term Work Marks:", font=('TkDefaultFont', 23))
        label_term_work.grid(row=5, column=0, padx=18, pady=13)
        entry_term_work = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_term_work.grid(row=5, column=1, padx=18, pady=13)

        label_extra_test = CTkLabel(course_markings_form_frame, text="Extra Test Marks:", font=('TkDefaultFont', 23))
        label_extra_test.grid(row=6, column=0, padx=18, pady=13)
        entry_extra_test = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_extra_test.grid(row=6, column=1, padx=18, pady=13)

        label_micro_project = CTkLabel(course_markings_form_frame, text="Micro Project Marks:",
                                       font=('TkDefaultFont', 23))
        label_micro_project.grid(row=7, column=0, padx=18, pady=13)
        entry_micro_project = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_micro_project.grid(row=7, column=1, padx=18, pady=13)

        label_mcq_assignments = CTkLabel(course_markings_form_frame, text="MCQ/Assignments Marks:",
                                         font=('TkDefaultFont', 23))
        label_mcq_assignments.grid(row=8, column=0, padx=18, pady=13)
        entry_mcq_assignments = CTkEntry(course_markings_form_frame, font=('TkDefaultFont', 23))
        entry_mcq_assignments.grid(row=8, column=1, padx=18, pady=13)

        # Create and place submit button
        submit_button = CTkButton(course_markings_form_frame, text="Next", command=submit_form,
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=9, column=0, columnspan=2, pady=10)

        course_markings_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def get_co(self):
        def add_cos():
            cos = []
            for i in range(no_of_co):
                txt = co_entry[i].get("1.0", "end-1c")
                if txt == "":
                    messagebox.showwarning("error", "Enter all fields")
                    return
                cos.append(txt)
            query = f'select course_abbr from course_details_{self.program_code} where course_code = %s'
            val = [self.course_code]
            self.cur.execute(query, val)
            res = self.cur.fetchall()
            course_abbr = res[0][0]
            query = f'CREATE TABLE IF NOT EXISTS course_outcomes_{course_abbr} (course_code varchar(10) DEFAULT NULL,course_outcome varchar(10) NOT NULL,outcome_title varchar(200) DEFAULT NULL,  PRIMARY KEY (course_outcome))'
            self.cur.execute(query)
            query = f'insert into course_outcomes_{course_abbr} values (%s,%s,%s)'

            for i in range(no_of_co):
                val = []
                val.append(self.course_code)
                val.append(f"CO {chr(97 + i)}")
                val.append(cos[i])
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Please provide correct input")
                    log.exception(e)
                    self.conn.rollback()
                    return

            for widget in self.window.winfo_children():
                widget.destroy()
            if self.num_pr != 0:
                self.map_co_with_pr()
            else:
                self.conn.commit()
                messagebox.showinfo("Success", "Course added successfully")
                self.show_admin_dashboard(self.window)
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Course Outcomes', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)
        add_co_form_frame = CTkScrollableFrame(self.window, width=450, height=500)

        no_of_co = int(self.num_co)
        co_labels = []
        co_entry = []

        for i in range(no_of_co):
            lbl = CTkLabel(add_co_form_frame, text=f"CO {chr(97 + i)} :", font=('TkDefaultFont', 20))
            co_labels.append(lbl)
            co_labels[i].grid(row=i, column=0, padx=18, pady=10)
            entry = CTkTextbox(add_co_form_frame, font=('TkDefaultFont', 18), width=300, height=60)
            co_entry.append(entry)
            co_entry[i].grid(row=i, column=1, padx=18, pady=10)

        txt = 'Submit' if self.num_pr == 0 else 'Next'

        submit_button = CTkButton(add_co_form_frame, text=txt, command=add_cos, font=('TkDefaultFont', 23))
        submit_button.grid(row=no_of_co, column=0, columnspan=2, pady=10)
        add_co_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def map_co_with_pr(self):
        def map_cos():
            mapped_nos = []
            for i in range(no_of_co):
                num = map_pr_entry[i].get()
                if not num:
                    messagebox.showwarning("error", "Enter all fields")
                    return
                num = int(num)
                mapped_nos.append(num)
            if sum(mapped_nos) != self.num_pr:
                messagebox.showwarning("error", f"Input doesn't adds up to {self.num_pr}")
                return

            query = f'select course_abbr from course_details_{self.program_code} where course_code = %s'
            val = [self.course_code]
            self.cur.execute(query, val)
            res = self.cur.fetchall()
            course_abbr = res[0][0]
            # query = f'CREATE TABLE IF NOT EXISTS course_outcomes_{course_abbr} (course_code varchar(10) DEFAULT NULL,course_outcome varchar(10) NOT NULL,outcome_title varchar(200) DEFAULT NULL,  PRIMARY KEY (course_outcome))'
            query = f'CREATE TABLE IF NOT EXISTS co_wise_experiments_{course_abbr} (course_code varchar(10) DEFAULT NULL,'
            for i in range(self.num_co):
                col = f' CO_{chr(97 + i)} int(11) NOT NULL'
                query += col
                if i != (self.num_co - 1):
                    query += ','
                else:
                    query += ')'

            self.cur.execute(query)
            query = f'insert into co_wise_experiments_{course_abbr} values (%s,'
            for i in range(self.num_co):
                query += ' %s'
                if i != (self.num_co - 1):
                    query += ','
                else:
                    query += ')'

            val = [self.course_code]
            for i in range(no_of_co):
                val.append(mapped_nos[i])

            try:
                self.cur.execute(query, val)
            except Exception as e:
                messagebox.showerror("Error", "Please provide correct input")
                self.conn.rollback()
                log.exception(e)
                return

            self.conn.commit()
            messagebox.showinfo("Success", "Course added successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Mapping of Practicals', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)
        map_co_form_frame = CTkFrame(self.window)

        no_of_co = int(self.num_co)
        map_pr_labels = []
        map_pr_entry = []

        for i in range(no_of_co):
            lbl = CTkLabel(map_co_form_frame, text=f"No. of practicals mapping CO {chr(97 + i)} :",
                           font=('TkDefaultFont', 23))
            map_pr_labels.append(lbl)
            map_pr_labels[i].grid(row=i, column=0, padx=18, pady=10)
            entry = CTkEntry(map_co_form_frame, font=('TkDefaultFont', 20))
            map_pr_entry.append(entry)
            map_pr_entry[i].grid(row=i, column=1, padx=18, pady=10)

        submit_button = CTkButton(map_co_form_frame, text="Submit", command=map_cos, font=('TkDefaultFont', 23))
        submit_button.grid(row=no_of_co, column=0, columnspan=2, pady=10)
        map_co_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def add_year(self):
        def submit(event):
            year = entry_year.get()
            scheme = scheme_dropdown.get()
            if not year:
                messagebox.showwarning("Error", "Please provide value")
                return

            query = 'insert into academic_years values (%s,%s)'
            val = [year, scheme]
            try:
                self.cur.execute(query, val)
            except Exception as e:
                messagebox.showwarning("Error", "Year and scheme already exist")
                log.exception(e)
                self.conn.rollback()
                return
            self.conn.commit()
            messagebox.showinfo("Success", "Academic year added successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Add new academic year', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)
        add_year_form_frame = CTkFrame(self.window)
        label_year = CTkLabel(add_year_form_frame, text="Enter year:", font=('TkDefaultFont', 23))
        label_year.grid(row=0, column=0, padx=18, pady=13)
        entry_year = CTkEntry(add_year_form_frame, font=('TkDefaultFont', 23), width=200,
                              placeholder_text='ex. 2020-2021')
        entry_year.bind('<Return>', submit)
        entry_year.grid(row=0, column=1, padx=18, pady=30)

        schemes = []
        query = "SELECT scheme FROM schemes"
        self.cur.execute(query)
        res = self.cur.fetchall()
        for row in res:
            schemes.append(row[0])

        label_scheme = CTkLabel(add_year_form_frame, text="Scheme:", font=('TkDefaultFont', 23))
        label_scheme.grid(row=1, column=0, padx=18, pady=15)
        scheme_dropdown = CTkComboBox(add_year_form_frame, state="readonly", values=schemes, font=('TkDefaultFont', 23))
        scheme_dropdown.grid(row=1, column=1, padx=18, pady=15)

        submit_button = CTkButton(add_year_form_frame, text="Submit", command=lambda: submit(1),
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=2, column=0, columnspan=2, pady=10)
        add_year_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def add_scheme(self):
        def submit(event):
            scheme = entry_scheme.get()
            if not scheme:
                messagebox.showwarning("Error", "Please provide value")
                return
            elif len(scheme) != 1:
                messagebox.showwarning("Error", "Please provide correct value")
                return

            query = 'insert into schemes values (%s)'
            val = [scheme]
            try:
                self.cur.execute(query, val)
            except Exception:
                messagebox.showwarning("Error", "Please provide correct value")
                self.conn.rollback()
                return
            self.conn.commit()
            messagebox.showinfo("Success", "Scheme added successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Add new Scheme', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)
        add_scheme_form_frame = CTkFrame(self.window)
        label_scheme_name = CTkLabel(add_scheme_form_frame, text="Enter scheme:", font=('TkDefaultFont', 23))
        label_scheme_name.grid(row=0, column=0, padx=18, pady=13)
        entry_scheme = CTkEntry(add_scheme_form_frame, font=('TkDefaultFont', 23))
        entry_scheme.bind('<Return>', submit)
        entry_scheme.grid(row=0, column=1, padx=18, pady=30)
        submit_button = CTkButton(add_scheme_form_frame, text="Submit", command=lambda: submit(1),
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=1, column=0, columnspan=2, pady=10)
        add_scheme_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def add_num_po_pso(self):
        def submit():
            try:
                num_po = int(entry_num_po.get())
                num_pso = int(entry_num_pso.get())
            except Exception as e:
                messagebox.showwarning("Error", "Please provide valid number")
                return

            query = 'UPDATE `programs` SET `num_po` = %s, `num_pso` = %s WHERE (`program_code` = %s)'
            val = [num_po, num_pso, self.program_code]
            try:
                self.cur.execute(query, val)
            except Exception:
                messagebox.showwarning("Error", "Please provide correct value")
                self.conn.rollback()
                return
            self.add_po_pso(num_po, num_pso)

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Add PO & PSO', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)
        add_po_form_frame = CTkFrame(self.window)

        label_num_po = CTkLabel(add_po_form_frame, text="Number of PO:", font=('TkDefaultFont', 23))
        label_num_po.grid(row=0, column=0, padx=18, pady=13)
        entry_num_po = CTkEntry(add_po_form_frame, font=('TkDefaultFont', 23))
        entry_num_po.grid(row=0, column=1, padx=18, pady=13)

        label_num_pso = CTkLabel(add_po_form_frame, text="Number of PSO:", font=('TkDefaultFont', 23))
        label_num_pso.grid(row=1, column=0, padx=18, pady=13)
        entry_num_pso = CTkEntry(add_po_form_frame, font=('TkDefaultFont', 23))
        entry_num_pso.grid(row=1, column=1, padx=18, pady=13)

        submit_button = CTkButton(add_po_form_frame, text="Submit", command=submit, font=('TkDefaultFont', 23))
        submit_button.grid(row=2, column=0, columnspan=2, pady=10)
        add_po_form_frame.place(relx=.5, rely=.5, anchor=CENTER)

    def add_po_pso(self, num_po, num_pso):
        def submit():
            po = []
            pso = []

            for i in range(num_po):
                txt = po_entry[i].get("1.0", "end-1c")
                if txt == "":
                    messagebox.showwarning("error", "Enter all fields")
                    return
                po.append(txt)

            for i in range(num_pso):
                txt = pso_entry[i].get("1.0", "end-1c")
                if txt == "":
                    messagebox.showwarning("error", "Enter all fields")
                    return
                pso.append(txt)

            query = f'CREATE TABLE IF NOT EXISTS program_outcomes_{self.program_code} (program_code varchar(10) DEFAULT NULL,program_outcome varchar(10) NOT NULL,outcome_title varchar(200) DEFAULT NULL,  PRIMARY KEY (program_outcome))'
            self.cur.execute(query)
            query = f'insert into program_outcomes_{self.program_code} values (%s,%s,%s)'

            for i in range(num_po):
                val = []
                val.append(self.program_code)
                val.append(f"PO {1 + i}")
                val.append(po[i])
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Please provide correct input")
                    self.conn.rollback()
                    log.exception(e)
                    return

            query = f'CREATE TABLE IF NOT EXISTS program_specific_outcomes_{self.program_code} (program_code varchar(10) DEFAULT NULL,program_specific_outcome varchar(10) NOT NULL,outcome_title varchar(200) DEFAULT NULL,  PRIMARY KEY (program_specific_outcome))'
            self.cur.execute(query)
            query = f'insert into program_specific_outcomes_{self.program_code} values (%s,%s,%s)'

            for i in range(num_pso):
                val = []
                val.append(self.program_code)
                val.append(f"PSO {1 + i}")
                val.append(pso[i])
                try:
                    self.cur.execute(query, val)
                except Exception as e:
                    messagebox.showerror("Error", "Please provide correct input")
                    self.conn.rollback()
                    log.exception(e)
                    return

            self.conn.commit()
            messagebox.showinfo("Success", "PO-PSO added successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Add PO & PSO', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        add_po_form_frame = CTkScrollableFrame(self.window, width=450, height=600)

        po_labels = []
        po_entry = []
        pso_labels = []
        pso_entry = []

        for i in range(num_po):
            lbl = CTkLabel(add_po_form_frame, text=f"PO {1 + i} :", font=('TkDefaultFont', 20))
            po_labels.append(lbl)
            po_labels[i].grid(row=i, column=0, padx=18, pady=8)
            entry = CTkTextbox(add_po_form_frame, font=('TkDefaultFont', 18), width=300, height=60)
            po_entry.append(entry)
            po_entry[i].grid(row=i, column=1, padx=18, pady=8)

        for i in range(num_pso):
            lbl = CTkLabel(add_po_form_frame, text=f"PSO {1 + i} :", font=('TkDefaultFont', 20))
            pso_labels.append(lbl)
            pso_labels[i].grid(row=i + num_po, column=0, padx=18, pady=8)
            entry = CTkTextbox(add_po_form_frame, font=('TkDefaultFont', 18), width=300, height=60)
            pso_entry.append(entry)
            pso_entry[i].grid(row=i + num_po, column=1, padx=18, pady=8)

        submit_button = CTkButton(add_po_form_frame, command=submit, text="Submit", font=('TkDefaultFont', 23))
        submit_button.grid(row=num_po + num_pso, column=0, columnspan=2, pady=10)
        add_po_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def modify_staff(self):
        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)
        header = CTkLabel(self.window, text='Modify Staff', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        modify_staff_btn_frame = CTkFrame(self.window)
        
        btn_change_staff = CTkButton(modify_staff_btn_frame, text='Change Staff Password',
                                     command=self.change_staff_pass, height=100, font=('arial', 20))
        btn_change_staff.grid(row=0, column=1, padx=(20,10), pady=30)
        btn_remove_staff = CTkButton(modify_staff_btn_frame, text='Remove Staff', command=self.remove_staff, height=100,
                                     font=('arial', 20))
        btn_remove_staff.grid(row=0, column=2, padx=10, pady=30)
        btn_register_pc = CTkButton(modify_staff_btn_frame, text='Register PC with Server', command=self.register_pc, height=100,
                                     font=('arial', 20))
        btn_register_pc.grid(row=0, column=3, padx=(10, 20), pady=30)

        modify_staff_btn_frame.place(relx=0.5, rely=0.2, anchor=N)
        pass

    def assign_subject(self):
        def submit():
            staff_name = staff_dropdown.get()
            subject = subject_dropdown.get()
            acad_year = years_dropdown.get()
            scheme = acad_year[10]
            acad_year = acad_year[:9]
            exam = exam_dropdown.get()

            if not staff_name or not subject or not acad_year or not scheme or not exam:
                messagebox.showwarning("Error", "Select all fields")
                return

            query = f'CREATE TABLE IF NOT EXISTS assigned_staffs_{self.program_code} (`staff_name` varchar(100) DEFAULT NULL,`course_abbr` varchar(10) DEFAULT NULL,`course_name` varchar(100) DEFAULT NULL,`academic_year` varchar(10) DEFAULT NULL,`scheme` varchar(1) DEFAULT NULL,`examination` varchar(10) DEFAULT NULL,CONSTRAINT `unique_keys` UNIQUE (staff_name,course_abbr,course_name,academic_year,scheme,examination))'
            self.cur.execute(query)

            query = f'select course_name from course_details_{self.program_code} where course_abbr = "{subject}"'
            self.cur.execute(query)
            res = self.cur.fetchall()
            sub_name = res[0][0]

            query = f'insert into assigned_staffs_{self.program_code} values (%s,%s,%s,%s,%s,%s)'
            val = [staff_name, subject, sub_name, acad_year, scheme, exam]
            try:
                self.cur.execute(query, val)
            except Exception as e:
                messagebox.showerror("Error", "Staff is already assigned")
                log.exception(e)
                self.conn.rollback()
                return
            self.conn.commit()
            messagebox.showinfo("Success", "Staff assigned successfully")
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)

        def set_exam(_):
            sub = subject_dropdown.get()
            self.cur.execute(f'select semester from course_details_{self.program_code} where course_abbr = "{sub}"')
            sem = self.cur.fetchall()[0][0]
            exam_dropdown.set(exams[sem % 2])
            pass

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        query = f'select staff_name from staffs_{self.program_code}'
        try:
            self.cur.execute(query)
        except Exception as e:
            messagebox.showwarning("Error", "No staffs created yet")
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No staffs created yet")
            return

        staffs = []
        for row in res:
            staffs.append(row[0])

        query = f'select course_abbr from course_details_{self.program_code} where program_code = "{self.program_code}"'
        try:
            self.cur.execute(query)
        except Exception as e:
            messagebox.showwarning("Error", "No subjects created yet")
            return
        res = self.cur.fetchall()
        if len(res) <= 0:
            messagebox.showwarning("Error", "No subjects created yet")
            return

        courses = []
        for row in res:
            courses.append(row[0])

        query = f'select academic_year,scheme from academic_years'
        self.cur.execute(query)
        res = self.cur.fetchall()
        years = []

        for row in res:
            years.append(row[0] + " " + row[1])

        exams = ["SUMMER", "WINTER"]

        header = CTkLabel(self.window, text='Assign Staff to subject', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        assign_sub_form_frame = CTkFrame(self.window)

        label_staff = CTkLabel(assign_sub_form_frame, text="Select Staff :", font=('TkDefaultFont', 23))
        label_staff.grid(row=0, column=0, padx=18, pady=15)
        staff_dropdown = CTkComboBox(assign_sub_form_frame, state="readonly", values=staffs, font=('TkDefaultFont', 23),
                                     width=250)
        staff_dropdown.grid(row=0, column=1, padx=18, pady=15)
        label_subject = CTkLabel(assign_sub_form_frame, text="Select Course :", font=('TkDefaultFont', 23))
        label_subject.grid(row=1, column=0, padx=18, pady=15)
        subject_dropdown = CTkComboBox(assign_sub_form_frame, state="readonly", values=courses,
                                       font=('TkDefaultFont', 23), width=250, command=set_exam)
        subject_dropdown.grid(row=1, column=1, padx=18, pady=15)

        label_years = CTkLabel(assign_sub_form_frame, text="Academic Year :", font=('TkDefaultFont', 23))
        label_years.grid(row=2, column=0, padx=18, pady=15)
        years_dropdown = CTkComboBox(assign_sub_form_frame, state="readonly", values=years, font=('TkDefaultFont', 23),
                                     width=250)
        years_dropdown.grid(row=2, column=1, padx=18, pady=15)

        label_exam = CTkLabel(assign_sub_form_frame, text="Examination :", font=('TkDefaultFont', 23))
        label_exam.grid(row=3, column=0, padx=18, pady=15)
        exam_dropdown = CTkComboBox(assign_sub_form_frame, state="readonly", values=exams,
                                    font=('TkDefaultFont', 23), width=250, )
        exam_dropdown.grid(row=3, column=1, padx=18, pady=15)

        submit_button = CTkButton(assign_sub_form_frame, text="Submit", command=submit, font=('TkDefaultFont', 23))
        submit_button.grid(row=4, column=0, columnspan=2, pady=10)
        assign_sub_form_frame.place(relx=.5, rely=.5, anchor=CENTER)

    def remove_staff(self):
        def remove():
            if not messagebox.askyesno("Warning", "Are you sure ??"):
                return
            staff_name = staff_dropdown.get()
            query = f'delete from staffs_{self.program_code} where staff_name = "{staff_name}"'
            try:
                self.cur.execute(query)
            except Exception as e:
                log.exception(e)
                messagebox.showwarning('Error', 'Unknown error occurred')
                self.conn.rollback()
                return
            messagebox.showinfo('Success', 'Staff removed successfully')
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)
            self.conn.commit()
            pass

        if not messagebox.askyesno("Warning", "Are you sure to remove staff from database ??"):
            return

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        query = f'select staff_name from staffs_{self.program_code}'
        try:
            self.cur.execute(query)
        except Exception as e:
            messagebox.showwarning("Error", "No staffs created yet")
            log.exception(e)
            return
        temp = self.cur.fetchall()
        if len(temp) <= 0:
            messagebox.showwarning("Error", "No staffs created yet")
            return

        header = CTkLabel(self.window, text='Add PO & PSO', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        remove_staff_form_frame = CTkFrame(self.window)

        staffs = []
        query = f"SELECT staff_name FROM staffs_{self.program_code}"
        self.cur.execute(query)
        res = self.cur.fetchall()
        for row in res:
            staffs.append(row[0])

        label_staff = CTkLabel(remove_staff_form_frame, text="Select Staff:", font=('TkDefaultFont', 23))
        label_staff.grid(row=3, column=0, padx=18, pady=13)
        staff_dropdown = CTkComboBox(remove_staff_form_frame, state="readonly", values=staffs,
                                     font=('TkDefaultFont', 23), width=250)
        staff_dropdown.grid(row=3, column=1, padx=18, pady=13)

        submit_button = CTkButton(remove_staff_form_frame, text="Remove", command=remove, font=('TkDefaultFont', 23))
        submit_button.grid(row=10, column=0, columnspan=2, pady=13)

        remove_staff_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def change_staff_pass(self):
        def change_pass(event):
            passwd = entry_password.get()
            cnfpasswd = entry_cnfpassword.get()
            staff_name = staff_dropdown.get()

            # Validate if fields are not empty
            if not cnfpasswd or not passwd or not staff_name:
                messagebox.showwarning("Error", "Please fill in all fields")
                return
            elif cnfpasswd != passwd:
                messagebox.showwarning("Error", "Both passwords should match")
                return
            if not messagebox.askyesno("Warning", "Are you sure to change password ??"):
                return

            query = f'update staffs_{self.program_code} set staff_password = "{cnfpasswd}" where staff_name = "{staff_name}"'
            try:
                self.cur.execute(query)
            except Exception as e:
                messagebox.showerror("error", 'unexpected update error occurred')
                self.conn.rollback()
                log.exception(e)
            messagebox.showinfo('Success', 'Password changed successfully')
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)
            self.conn.commit()

        for widget in self.window.winfo_children():
            widget.destroy()

        btn_back = CTkButton(self.window, text='Go to dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        query = f'select staff_name from staffs_{self.program_code}'
        try:
            self.cur.execute(query)
        except Exception as e:
            messagebox.showwarning("Error", "No staffs created yet")
            log.exception(e)
            return
        temp = self.cur.fetchall()
        if len(temp) <= 0:
            messagebox.showwarning("Error", "No staffs created yet")
            return

        header = CTkLabel(self.window, text='Change Staff Password', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.00, anchor=N)

        change_staff_pass_form_frame = CTkFrame(self.window)

        staffs = []
        query = f"SELECT staff_name FROM staffs_{self.program_code}"
        self.cur.execute(query)
        res = self.cur.fetchall()
        for row in res:
            staffs.append(row[0])

        label_staff = CTkLabel(change_staff_pass_form_frame, text="Select Staff:", font=('TkDefaultFont', 23))
        label_staff.grid(row=0, column=0, padx=18, pady=13)
        staff_dropdown = CTkComboBox(change_staff_pass_form_frame, state="readonly", values=staffs,
                                     font=('TkDefaultFont', 23), width=250)
        staff_dropdown.grid(row=0, column=1, padx=18, pady=13)

        label_password = CTkLabel(change_staff_pass_form_frame, text="Password:", font=('TkDefaultFont', 23))
        label_password.grid(row=1, column=0, padx=18, pady=18)
        entry_password = CTkEntry(change_staff_pass_form_frame, show="*", font=('TkDefaultFont', 23), width=250)
        entry_password.grid(row=1, column=1, padx=18, pady=18)

        label_cnfpassword = CTkLabel(change_staff_pass_form_frame, text="Confirm Password:", font=('TkDefaultFont', 23))
        label_cnfpassword.grid(row=2, column=0, padx=18, pady=18)
        entry_cnfpassword = CTkEntry(change_staff_pass_form_frame, show="*", font=('TkDefaultFont', 23), width=250)
        entry_cnfpassword.bind('<Return>', change_pass)
        entry_cnfpassword.grid(row=2, column=1, padx=18, pady=18)

        submit_button = CTkButton(change_staff_pass_form_frame, text="Change Password", command=lambda: change_pass(1),
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=3, column=0, columnspan=2, pady=13)

        change_staff_pass_form_frame.place(relx=.5, rely=.5, anchor=CENTER)
        pass

    def register_pc(self):
        def submit(_):
            hostname = entry_pc_hostname.get()
            if not hostname:
                messagebox.showwarning('Error','Enter The hostname')
                return
            query = f'create user "root"@"{hostname}" IDENTIFIED BY "manager"'
            try:
                self.cur.execute(query)
            except Exception as e:
                messagebox.showwarning("error",'Error occurred while registering PC')
                log.exception(e)
                return
            query = f'GRANT ALL PRIVILEGES ON *. * TO "root"@"{hostname}" WITH GRANT OPTION'
            try:
                self.cur.execute(query)
            except Exception as e:
                messagebox.showwarning("error",'Error occurred while registering PC')
                log.exception(e)
                return
            self.cur.execute('FLUSH PRIVILEGES')
            for widget in self.window.winfo_children():
                widget.destroy()
            self.show_admin_dashboard(self.window)
            self.conn.commit()
            messagebox.showinfo('Success','PC added successfully')

        for widget in self.window.winfo_children():
            widget.destroy()
        btn_back = CTkButton(self.window, text='Go Back', command=self.go_back_dashboard)
        btn_back.place(relx=0.01, rely=0.05)

        header = CTkLabel(self.window, text='Register New PC', font=('comic sans ms', 25))
        header.place(relx=0.5, rely=0.05, anchor=N)
        add_pc_form_frame = CTkFrame(self.window)
        label_pc_hostname_name = CTkLabel(add_pc_form_frame, text="Enter PC hostname:", font=('TkDefaultFont', 23))
        label_pc_hostname_name.grid(row=0, column=0, padx=18, pady=13)
        entry_pc_hostname = CTkEntry(add_pc_form_frame, font=('TkDefaultFont', 23),width=250)
        entry_pc_hostname.bind('<Return>', submit)
        entry_pc_hostname.grid(row=0, column=1, padx=18, pady=30)
        submit_button = CTkButton(add_pc_form_frame, text="Submit", command=lambda: submit(1),
                                  font=('TkDefaultFont', 23))
        submit_button.grid(row=1, column=0, columnspan=2, pady=10)
        add_pc_form_frame.place(relx=.5, rely=.5, anchor=CENTER)

        pass


    def attainment(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        lbl_welcome = CTkLabel(self.window, text=f'Welcome {self.admin_name}\nAttainment', font=('comic sans ms', 30))
        lbl_welcome.place(relx=0.5, rely=0.025, anchor=N)

        btn_back = CTkButton(self.window, text='Go to Dashboard', command=self.go_back_dashboard)
        btn_back.place(relx=0.88, rely=0.05)

        screen_height = self.window.winfo_screenheight()
        screen_width = self.window.winfo_screenwidth()

        sub_buttons_frame = CTkScrollableFrame(self.window, width=screen_width * 0.97,
                                               height=screen_height - (screen_height * 0.28))
        sub_buttons_frame.place(relx=0.006, rely=0.18)
        query = f'select course_abbr,course_name,academic_year,scheme,examination from `assigned_staffs_{self.program_code.lower()}`'

        try:
            self.cur.execute(query)
        except Exception as e:
            log.exception(e)
            messagebox.showwarning("Error", "No subjects assigned yet to the staff or staff not created")
            self.go_back_dashboard()
            return
        res = self.cur.fetchall()

        if len(res) == 0:
            messagebox.showwarning("Error", "No subjects assigned yet to the staff or staff not created")
            self.go_back_dashboard()
            return

        res.reverse()
        btn_info_arr = []

        frame_width = screen_width * 0.97
        row_num = 0
        col_num = 0
        limit = frame_width // 320
        log.info('Frame Width = '+str(frame_width))

        colors = [['#A8CD9F', '#58A399', '#505050', '#FFFDCB'], ['#FFB38E', '#FF8E8F', '#505050', '#FFFDCB']]
        for i in range(len(res)):
            pad_left = 10
            pad_right = 10
            if col_num == limit:
                col_num = 0
                row_num += 1

            if col_num == 0:
                pad_left = (frame_width - (limit * 320)) // 2
            elif col_num == limit - 1:
                pad_right = (frame_width - (limit * 320)) // 2

            text = res[i][0] + " " + res[i][2] + " " + res[i][3] + " " + res[i][4]
            btn_info_arr.append([res[i][0], res[i][2], res[i][3], res[i][4]])
            btn = CTkButton(sub_buttons_frame, text=text,
                            command=lambda j=btn_info_arr[i]: at.show_subject_data(j, self.program_code, self.window,
                                                                                   self),
                            border_width=2, width=300, height=250, fg_color=colors[i % 2][0], font=('', 20), anchor=N,
                            border_spacing=20, hover_color=colors[i % 2][1], text_color=colors[i % 2][2],
                            border_color=colors[i % 2][3])
            btn.grid(row=row_num, column=col_num, padx=(pad_left, pad_right), pady=15)
            col_num += 1
        return

    def go_back_dashboard(self):
        if not messagebox.askyesno("Warning", "Are you sure want to go back ??"):
            return
        for widget in self.window.winfo_children():
            widget.destroy()
        self.conn.rollback()
        self.show_admin_dashboard(self.window)
        pass

    def show_admin_dashboard(self, win):
        self.window = win
        lbl_welcome = CTkLabel(self.window, text=f'Welcome {self.admin_name}', font=('comic sans ms', 30))
        lbl_welcome.place(relx=0.5, rely=0.05, anchor=N)

        buttons_frame = CTkFrame(self.window)
        btn_add_staff = CTkButton(buttons_frame, text='Add Staff', command=self.add_staff, height=100,
                                  font=('arial', 20))
        btn_add_staff.grid(row=0, column=0, padx=(20, 10), pady=30)
        btn_add_sub = CTkButton(buttons_frame, text='Add Subject', command=self.add_subject, height=100,
                                font=('arial', 20))
        btn_add_sub.grid(row=0, column=1, padx=10, pady=30)
        btn_ass_sub = CTkButton(buttons_frame, text='  Assign Subject  ', command=self.assign_subject, height=100,
                                font=('arial', 20))
        btn_ass_sub.grid(row=0, column=2, padx= 10, pady=30)
        btn_attainment = CTkButton(buttons_frame, text='Attainment', command=self.attainment, height=100,
                                   font=('arial', 20))
        btn_attainment.grid(row=0, column=3, padx=(10, 20), pady=30)
        btn_year = CTkButton(buttons_frame, text='Academic year', command=self.add_year, height=100, font=('arial', 20))
        btn_year.grid(row=1, column=0, padx=(20, 10), pady=(0, 30))
        btn_po = CTkButton(buttons_frame, text='Set PO & PSO', command=self.add_num_po_pso, height=100,
                           font=('arial', 20))
        btn_po.grid(row=1, column=1, padx=10, pady=(0, 30))
        btn_scheme = CTkButton(buttons_frame, text='Add new scheme', command=self.add_scheme, height=100,
                               font=('arial', 20))
        btn_scheme.grid(row=1, column=2, padx=10, pady=(0, 30))
        btn_modify_staff = CTkButton(buttons_frame, text='Modify Staff', command=self.modify_staff, height=100,
                                     font=('arial', 20))
        btn_modify_staff.grid(row=1, column=3, padx=(10, 20), pady=(0, 30))
        buttons_frame.place(relx=0.5, rely=0.2, anchor=N)

        return