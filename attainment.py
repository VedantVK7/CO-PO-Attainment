import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

import matplotlib.pyplot as plt
import mysql.connector as mc
from customtkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import GetValues as Gv
import logging as log


def show_subject_data(btn_info, program_code, window, user):
    log.basicConfig(filename='logs.log',
                    filemode='a',
                    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    level=log.NOTSET)

    screen_height = window.winfo_screenheight()
    screen_width = window.winfo_screenwidth()

    conn = mc.connect(host='localhost', user='root', password='manager', database='sesp')
    cur = conn.cursor()

    info_dict = {"course_abbr": btn_info[0], "academic_year": btn_info[1], "scheme": btn_info[2],
                 "examination": btn_info[3]}

    cur.execute(
        f'select course_code from course_details_{program_code} where course_abbr = "{info_dict["course_abbr"]}"')
    course_code = cur.fetchall()[0][0]

    values = Gv.get_sub_details(course_code, program_code=program_code)
    try:
        cur.execute(
            f'select * from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        res = cur.fetchall()
    except Exception as e:
        messagebox.showwarning("Error", "No student data present.\nFill it first")
        log.exception(e)
        return
    else:
        if len(res) == 0:
            messagebox.showwarning("Error", "No student data present.\nFill it first")
            return

    for widget in window.winfo_children():
        widget.destroy()

    btn_back = CTkButton(window, text='Go to Dashboard', command=user.go_back_dashboard)
    btn_back.place(relx=0.88, rely=0.05)

    header = CTkLabel(window,
                      text=f'Attainment {info_dict["course_abbr"]} {info_dict["academic_year"]} {info_dict["scheme"]} {info_dict["examination"]}',
                      font=('comic sans ms', 25))
    header.place(relx=0.6, rely=0.05, anchor=N)


    table_frame = CTkScrollableFrame(window, width=screen_width * 0.74,fg_color='#FFFFFF',
                                     height=(screen_height * 0.72))
    table_frame.place(relx=0.24, rely=0.18)

    nav_frame = CTkScrollableFrame(window, width=screen_width * 0.22,
                                   height=(screen_height * 0.9))
    nav_frame.place(relx=0)

    frame_width = screen_width * 0.23

    # laptop width and height
    # screen_width += (screen_width / 4)
    # screen_height += (screen_height / 4)

    tb_frame_width = screen_width * 0.75
    tb_frame_height = screen_height * 0.72

    courses_lbl = CTkLabel(nav_frame, text='Calculate\nAttainment', font=('comic sans ms', 20))
    courses_lbl.grid(row=0, column=0, padx=(frame_width - 100) // 2, pady=20)

    query = f'CREATE TABLE IF NOT EXISTS `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` ( '

    count = 0
    btn_arr = []
    btn_info_arr = []
    course_type = values["course_type"]
    for i in course_type:
        if course_type[i]:
            if count != 0:
                query += ', '
            count += 1
            query += i.upper() + ' float(10)'
            text = i.upper().replace('_', ' ')
            btn_info_arr.append(i)
            btn = CTkButton(nav_frame, text=text,
                            command=lambda j=btn_info_arr[count - 1]: attainment(j, info_dict, program_code,
                                                                                 table_frame,tb_frame_width,tb_frame_height),
                            border_color='#008DDA', border_width=2, width=200, height=40, corner_radius=21,
                            fg_color='#41C9E2', font=('', 13),
                            text_color='#505050', hover_color='#ACE2E1')
            btn_arr.append(btn)
            btn_arr[count - 1].grid(row=1 + count, column=0, padx=(frame_width - 200) // 2, pady=20)

    query += ')'
    try:
        cur.execute(query)
    except Exception as e:
        messagebox.showwarning("Error", "Error occurred")
        log.exception(e)
        conn.rollback()
        return

    course_exit_attainment = CTkButton(nav_frame, text="Course exit Attainment",
                                       command=lambda: attainment("course_exit", info_dict, program_code, table_frame, tb_frame_width,tb_frame_height),
                                       border_color='#008DDA', border_width=2, width=200, height=40, corner_radius=21,
                                       fg_color='#41C9E2', font=('', 13),
                                       text_color='#505050', hover_color='#ACE2E1')
    course_exit_attainment.grid(row=1 + count + 1, column=0, padx=(frame_width - 200) // 2, pady=20)
    total_internal_attainment = CTkButton(nav_frame, text="Total Internal Attainment",
                                          command=lambda: attainment("total_internal", info_dict, program_code,
                                                                     table_frame, tb_frame_width,tb_frame_height),
                                          border_color='#008DDA', border_width=2, width=200, height=40,
                                          corner_radius=21,
                                          fg_color='#41C9E2', font=('', 13),
                                          text_color='#505050', hover_color='#ACE2E1')
    total_internal_attainment.grid(row=1 + count + 2, column=0, padx=(frame_width - 200) // 2, pady=20)
    total_external_attainment = CTkButton(nav_frame, text="Total External Attainment",
                                          command=lambda: attainment("total_external", info_dict, program_code,
                                                                     table_frame, tb_frame_width,tb_frame_height),
                                          border_color='#008DDA', border_width=2, width=200, height=40,
                                          corner_radius=21,
                                          fg_color='#41C9E2', font=('', 13),
                                          text_color='#505050', hover_color='#ACE2E1')
    total_external_attainment.grid(row=1 + count + 3, column=0, padx=(frame_width - 200) // 2, pady=20)
    final_co_attainment_btn = CTkButton(nav_frame, text="Final CO Attainment",
                                        command=lambda: attainment('final_co', info_dict, program_code, table_frame, tb_frame_width,tb_frame_height),
                                        border_color='#008DDA', border_width=2, width=200, height=40,
                                        corner_radius=21,
                                        fg_color='#A8CD9F', font=('', 13),
                                        text_color='#505050', hover_color='#ACE2E1')
    final_co_attainment_btn.grid(row=1 + count + 4, column=0, padx=(frame_width - 200) // 2, pady=20)
    po_pso_attainment_btn = CTkButton(nav_frame, text="PO PSO Attainment",
                                      command=lambda: attainment('po_pso', info_dict, program_code, table_frame, tb_frame_width,tb_frame_height),
                                      border_color='#008DDA', border_width=2, width=200, height=40,
                                      corner_radius=21,
                                      fg_color='#A8CD9F', font=('', 13),
                                      text_color='#505050', hover_color='#ACE2E1')
    po_pso_attainment_btn.grid(row=1 + count + 5, column=0, padx=(frame_width - 200) // 2, pady=20)

    val = []
    query = f'insert into `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
    count = 0
    for i in course_type:
        if course_type[i]:
            if count != 0:
                query += ','
            count += 1
            val.append(None)
            query += '%s'
    query += ')'

    cur.execute(
        f'select * from `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
    res = cur.fetchall()
    if len(res) == 0:
        try:
            cur.execute(query, val)
        except Exception as e:
            conn.rollback()
            log.exception(e)
            messagebox.showerror("error", 'unexpected error occurred')
            return
    conn.commit()

    cur.execute(
        f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
    res = cur.fetchall()
    res = sorted(res, key=lambda x: x[0])

    columns = ('sr_no', 'roll', 'enroll', 'name')
    style = ttk.Style()
    style.configure("Treeview.Heading", font=(None, 14))
    style.configure("Treeview", font=(None, 11), bordercolor="#000000")

    table = ttk.Treeview(master=table_frame,
                         columns=columns,
                         height=25,
                         selectmode='browse',
                         show='headings')

    table.column("#1", anchor="c", minwidth=round(tb_frame_width * 0.1), width=round(tb_frame_width * 0.1))
    table.column("#2", anchor="c", minwidth=round(tb_frame_width * 0.18), width=round(tb_frame_width * 0.18))
    table.column("#3", anchor="c", minwidth=round(tb_frame_width * 0.27), width=round(tb_frame_width * 0.27))
    table.column("#4", anchor="w", minwidth=round(tb_frame_width * 0.4), width=round(tb_frame_width * 0.4))

    table.heading('sr_no', text='Sr. No.')
    table.heading('roll', text='Roll No.')
    table.heading('enroll', text='Enrollment No.')
    table.heading('name', text='Name of Student')

    students = []
    for i in range(len(res)):
        row = [(i + 1), res[i][0], res[i][1], res[i][2]]
        students.append(row)

    for i in students:
        table.insert('', END, values=i)

    table.grid(row=0, column=0, sticky='nsew', padx=(10, 5), pady=10)

    scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=table.yview)
    table.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=0, column=1, sticky='ns', pady=10)
    return


def attainment(category, info_dict, program_code, frame,frame_width,frame_height):
    def update_threshold():
        conn = mc.connect(host='localhost', user='root', password='manager', database='sesp')
        cur = conn.cursor()
        threshold_per = simpledialog.askfloat("Enter", "Enter Threshold %")
        if threshold_per is None:
            return
        if not (0 <= threshold_per <= 100):
            messagebox.showerror("error", "Invalid Threshold value")
            return

        query_1 = f'update `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` set {category} = {threshold_per}'
        try:
            cur.execute(query_1)
        except Exception as ex:
            messagebox.showwarning("Error", "Error")
            conn.rollback()
            log.exception(ex)
            return
        conn.commit()
        for wid in frame.winfo_children():
            wid.destroy()
        attainment(category, info_dict, program_code, frame,frame_width,frame_height)

    for widget in frame.winfo_children():
        widget.destroy()
    # print(frame_width)
    # print(frame_height)

    conn = mc.connect(host='localhost', user='root', password='manager', database='sesp')
    cur = conn.cursor()

    cur.execute(
        f'select course_code from course_details_{program_code} where course_abbr = "{info_dict["course_abbr"]}"')
    course_code = cur.fetchall()[0][0]
    values = Gv.get_sub_details(course_code, program_code=program_code)
    threshold = 0
    if category != 'course_exit' and category != 'total_internal' and category != 'total_external' and category != 'final_co' and category != 'po_pso':
        try:
            cur.execute(
                f'select {category} from `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
        except Exception as e:
            log.exception(e)
            res = None
        else:
            res = cur.fetchall()[0][0]

        if res is None:
            threshold = simpledialog.askfloat("Enter", "Enter Threshold %")
            if threshold is None:
                return
            if not (0 <= threshold <= 100):
                messagebox.showerror("error", "Invalid Threshold value")
                return
        else:
            threshold = res

        query = f'update `threshold_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` set {category} = {threshold}'
        try:
            cur.execute(query)
        except Exception as e:
            messagebox.showwarning("Error", "Error")
            conn.rollback()
            log.exception(e)
            return
        conn.commit()

    cur.execute(
        f'DROP TABLE IF EXISTS `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')

    query = f'CREATE TABLE IF NOT EXISTS `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`('
    for i in range(values['no_of_co']):
        if i != 0:
            query += ', '
        query += f'CO_{chr(97 + i)} float(10)'
    query += ')'
    cur.execute(query)


    # ATTAINMENT CALCULATIONS
    if category == 'micro_project' or category == 'ese_th' or category == 'ese_pr':
        try:
            cur.execute(
                f'select enrollment_no,{category} from `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error", "No student marks data present.\nFill it first")
            log.exception(e)
            return
        else:
            if len(res) == 0:
                messagebox.showwarning("Error", "No student marks data present.\nFill it first")
                return

        threshold_marks = values[category] * (threshold / 100)
        stud_above_threshold = 0
        stud_attempted = 0
        for i in range(len(res)):
            if (res[i][1] is not None) and (res[i][1] != 'AB'):
                stud_attempted += 1
                if res[i][1] >= threshold_marks:
                    # print(res[i][1], '>', threshold_marks)
                    stud_above_threshold += 1
                else:
                    # print(res[i][1], '<', threshold_marks)
                    pass

        attainment_per = round((stud_above_threshold / stud_attempted) * 100, 3)
        # print(attainment_per)
        attainment_level = 0
        if attainment_per >= 70:
            attainment_level = 3
        elif attainment_per >= 60:
            attainment_level = 2
        elif attainment_per >= 50:
            attainment_level = 1

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        val = []
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
            val.append(attainment_level)
        query += ')'
        try:
            cur.execute(query, val)
        except Exception as e:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            log.exception(e)
            return
        conn.commit()

    elif category == 'class_test':
        if values['exam_type'] == 'Offline':
            try:
                cur.execute(
                    f'select * from `stud_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                ct1_field_names = [i[0] for i in cur.description]
                res_ct_1 = cur.fetchall()
                cur.execute(
                    f'select * from `stud_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                ct2_field_names = [i[0] for i in cur.description]
                res_ct_2 = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No student class test marks data present.\nFill it first")
                log.exception(e)
                return
            else:
                if len(res_ct_1) == 0 or len(res_ct_2) == 0:
                    messagebox.showwarning("Error", "No student class test mark data present.\nFill it first")
                    return

            cur.execute(
                f'select * from `num_question_ct1_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            num_q1 = res[0][1]
            num_q2 = res[1][1]

            mapped_co = []
            for i in range(1, len(ct1_field_names)):
                co = ct1_field_names[i][-1]
                mapped_co.append(co)
                pass

            q1_threshold_marks = round(2 * (threshold / 100))
            q1_attempted = [0 for _ in range(num_q1)]
            q1_above_threshold = [0 for _ in range(num_q1)]
            for j in range(num_q1):
                for i in range(len(res_ct_1)):
                    if res_ct_1[i][j + 1] is not None:
                        q1_attempted[j] += 1
                        if res_ct_1[i][j + 1] >= q1_threshold_marks:
                            q1_above_threshold[j] += 1

            q2_threshold_marks = round(4 * (threshold / 100))
            q2_attempted = [0 for _ in range(num_q2)]
            q2_above_threshold = [0 for _ in range(num_q2)]
            for j in range(num_q2):
                for i in range(len(res_ct_1)):
                    if res_ct_1[i][j + num_q1 + 1] is not None:
                        q2_attempted[j] += 1
                        if res_ct_1[i][j + num_q1 + 1] >= q2_threshold_marks:
                            q2_above_threshold[j] += 1

            q1_attainment_per = [0 for _ in range(num_q1)]
            q2_attainment_per = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_per[i] = round((q1_above_threshold[i] / q1_attempted[i]) * 100, 3)
            for i in range(num_q2):
                q2_attainment_per[i] = round((q2_above_threshold[i] / q2_attempted[i]) * 100, 3)

            # print('ct1\nattempt', q1_attempted, q2_attempted)
            # print('above', q1_above_threshold, q2_above_threshold)
            # print('percentage', q1_attainment_per, q2_attainment_per,'\n')

            q1_attainment_level = [0 for _ in range(num_q1)]
            q2_attainment_level = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_level[i] = 3 if q1_attainment_per[i] >= 70 else 2 if q1_attainment_per[
                                                                                       i] >= 60 else 1 if \
                    q1_attainment_per[i] >= 50 else 0
            for i in range(num_q2):
                q2_attainment_level[i] = 3 if q2_attainment_per[i] >= 70 else 2 if q2_attainment_per[
                                                                                       i] >= 60 else 1 if \
                    q2_attainment_per[i] >= 50 else 0

            total_level = q1_attainment_level
            total_level.extend(q2_attainment_level)
            attainment_average_ct1 = [0 for _ in range(values['no_of_co'])]

            for i in range(len(mapped_co)):
                attainment_average_ct1[ord(mapped_co[i]) - 97] += total_level[i]
            for i in range(values['no_of_co']):
                try:
                    attainment_average_ct1[i] /= mapped_co.count(f'{chr(97 + i)}')
                except:
                    pass

            cur.execute(
                f'select * from `num_question_ct2_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            num_q1 = res[0][1]
            num_q2 = res[1][1]

            mapped_co = []
            for i in range(1, len(ct2_field_names)):
                co = ct2_field_names[i][-1]
                mapped_co.append(co)
                pass

            q1_threshold_marks = round(2 * (threshold / 100))
            q1_attempted = [0 for _ in range(num_q1)]
            q1_above_threshold = [0 for _ in range(num_q1)]
            for j in range(num_q1):
                for i in range(len(res_ct_2)):
                    if res_ct_2[i][j + 1] is not None:
                        q1_attempted[j] += 1
                        if res_ct_2[i][j + 1] >= q1_threshold_marks:
                            q1_above_threshold[j] += 1

            q2_threshold_marks = round(4 * (threshold / 100))
            q2_attempted = [0 for _ in range(num_q2)]
            q2_above_threshold = [0 for _ in range(num_q2)]
            for j in range(num_q2):
                for i in range(len(res_ct_2)):
                    if res_ct_2[i][j + num_q1 + 1] is not None:
                        q2_attempted[j] += 1
                        if res_ct_2[i][j + num_q1 + 1] >= q2_threshold_marks:
                            q2_above_threshold[j] += 1

            q1_attainment_per = [0 for _ in range(num_q1)]
            q2_attainment_per = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_per[i] = round((q1_above_threshold[i] / q1_attempted[i]) * 100, 3)
            for i in range(num_q2):
                q2_attainment_per[i] = round((q2_above_threshold[i] / q2_attempted[i]) * 100, 3)

            # print('ct2')
            # print('attempt', q1_attempted, q2_attempted)
            # print('above', q1_above_threshold, q2_above_threshold)
            # print('percentage', q1_attainment_per, q2_attainment_per)

            q1_attainment_level = [0 for _ in range(num_q1)]
            q2_attainment_level = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_level[i] = 3 if q1_attainment_per[i] >= 70 else 2 if q1_attainment_per[i] >= 60 else 1 if \
                    q1_attainment_per[i] >= 50 else 0
            for i in range(num_q2):
                q2_attainment_level[i] = 3 if q2_attainment_per[i] >= 70 else 2 if q2_attainment_per[i] >= 60 else 1 if \
                    q2_attainment_per[i] >= 50 else 0

            total_level = q1_attainment_level
            total_level.extend(q2_attainment_level)
            attainment_average_ct2 = [0 for _ in range(values['no_of_co'])]

            for i in range(len(mapped_co)):
                attainment_average_ct2[ord(mapped_co[i]) - 97] += total_level[i]
            for i in range(values['no_of_co']):
                try:
                    attainment_average_ct2[i] /= mapped_co.count(f'{chr(97 + i)}')
                except:
                    pass

            attainment_average = [0 for _ in range(values['no_of_co'])]
            for i in range(values['no_of_co']):
                attainment_average[i] = (attainment_average_ct1[i] + attainment_average_ct2[i])

            query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
            for i in range(values['no_of_co']):
                if i != 0:
                    query += ', '
                query += '%s'
            query += ')'
            try:
                cur.execute(query, attainment_average)
            except:
                conn.rollback()
                messagebox.showerror("error", 'unexpected error occurred')
                return
            conn.commit()
        #             messagebox.showinfo("done", f"calculated {attainment_average}")
        else:
            try:
                cur.execute(
                    f'select * from `stud_online_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res_ct_1 = cur.fetchall()
                cur.execute(
                    f'select * from `stud_online_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res_ct_2 = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No student online class test marks data present.\nFill it first")
                log.exception(e)
                return
            else:
                if len(res_ct_1) == 0 or len(res_ct_2) == 0:
                    messagebox.showwarning("Error", "No student online class test data present.\nFill it first")
                    return

            mapped_co = []
            cur.execute(
                f'select * from `stud_online_ct1_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            for i in range(len(res)):
                mapped_co.append(res[i][0])

            threshold_marks = round(values[category] * (threshold / 100))
            len(res_ct_1)
            stud_above_threshold = 0
            stud_attempted = 0
            for i in range(len(res_ct_1)):
                if res_ct_1[i][1] is not None:
                    stud_attempted += 1
                    if res_ct_1[i][1] >= threshold_marks:
                        stud_above_threshold += 1

            attainment_per = round((stud_above_threshold / stud_attempted) * 100, 3)
            attainment_level = 0
            if attainment_per >= 70:
                attainment_level = 3
            elif attainment_per >= 60:
                attainment_level = 2
            elif attainment_per >= 50:
                attainment_level = 1

            attainment_average_ct1 = [0 for _ in range(values['no_of_co'])]
            for i in range(len(mapped_co)):
                attainment_average_ct1[ord(mapped_co[i]) - 97] = attainment_level

            mapped_co = []
            cur.execute(
                f'select * from `stud_online_ct2_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            for i in range(len(res)):
                mapped_co.append(res[i][0])

            threshold_marks = round(values[category] * (threshold / 100))
            len(res_ct_2)
            stud_above_threshold = 0
            stud_attempted = 0
            for i in range(len(res_ct_2)):
                if res_ct_2[i][1] is not None:
                    stud_attempted += 1
                    if res_ct_2[i][1] >= threshold_marks:
                        stud_above_threshold += 1

            attainment_per = round((stud_above_threshold / stud_attempted) * 100, 3)
            attainment_level = 0
            if attainment_per >= 70:
                attainment_level = 3
            elif attainment_per >= 60:
                attainment_level = 2
            elif attainment_per >= 50:
                attainment_level = 1

            attainment_average_ct2 = [0 for _ in range(values['no_of_co'])]
            for i in range(len(mapped_co)):
                attainment_average_ct2[ord(mapped_co[i]) - 97] = attainment_level

            attainment_average = [0 for _ in range(values['no_of_co'])]
            for i in range(values['no_of_co']):
                attainment_average[i] = (attainment_average_ct1[i] + attainment_average_ct2[i])

            query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
            for i in range(values['no_of_co']):
                if i != 0:
                    query += ', '
                query += '%s'
            query += ')'
            try:
                cur.execute(query, attainment_average)
            except:
                conn.rollback()
                messagebox.showerror("error", 'unexpected error occurred')
                return
            conn.commit()

    elif category == 'extra_test':
        if values['exam_type'] == 'Offline':
            try:
                cur.execute(
                    f'select * from `stud_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                et_field_names = [i[0] for i in cur.description]
                res_et = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No student extra test marks data present.\nFill it first")
                log.exception(e)
                return
            else:
                if len(res_et) == 0:
                    messagebox.showwarning("Error", "No student extra test data present.\nFill it first")
                    return

            cur.execute(
                f'select * from `num_question_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            num_q1 = res[0][1]
            num_q2 = res[1][1]

            mapped_co = []
            for i in range(1, len(et_field_names)):
                co = et_field_names[i][-1]
                mapped_co.append(co)
                pass

            q1_threshold_marks = round(2 * (threshold / 100))
            q1_attempted = [0 for _ in range(num_q1)]
            q1_above_threshold = [0 for _ in range(num_q1)]
            for j in range(num_q1):
                for i in range(len(res_et)):
                    if res_et[i][j + 1] is not None:
                        q1_attempted[j] += 1
                        if res_et[i][j + 1] >= q1_threshold_marks:
                            q1_above_threshold[j] += 1

            q2_threshold_marks = round(4 * (threshold / 100))
            q2_attempted = [0 for _ in range(num_q2)]
            q2_above_threshold = [0 for _ in range(num_q2)]
            for j in range(num_q2):
                for i in range(len(res_et)):
                    if res_et[i][j + num_q1 + 1] is not None:
                        q2_attempted[j] += 1
                        if res_et[i][j + num_q1 + 1] >= q2_threshold_marks:
                            q2_above_threshold[j] += 1

            q1_attainment_per = [0 for _ in range(num_q1)]
            q2_attainment_per = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_per[i] = round((q1_above_threshold[i] / q1_attempted[i]) * 100, 3)
            for i in range(num_q2):
                q2_attainment_per[i] = round((q2_above_threshold[i] / q2_attempted[i]) * 100, 3)

            q1_attainment_level = [0 for _ in range(num_q1)]
            q2_attainment_level = [0 for _ in range(num_q2)]
            for i in range(num_q1):
                q1_attainment_level[i] = 3 if q1_attainment_per[i] >= 70 else 2 if q1_attainment_per[
                                                                                       i] >= 60 else 1 if \
                    q1_attainment_per[i] >= 50 else 0
            for i in range(num_q2):
                q2_attainment_level[i] = 3 if q2_attainment_per[i] >= 70 else 2 if q2_attainment_per[
                                                                                       i] >= 60 else 1 if \
                    q2_attainment_per[i] >= 50 else 0

            total_level = q1_attainment_level
            total_level.extend(q2_attainment_level)
            attainment_average = [0 for _ in range(values['no_of_co'])]

            for i in range(len(mapped_co)):
                attainment_average[ord(mapped_co[i]) - 97] += total_level[i]
            for i in range(values['no_of_co']):
                try:
                    attainment_average[i] /= mapped_co.count(f'{chr(97 + i)}')
                except:
                    pass

            query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
            for i in range(values['no_of_co']):
                if i != 0:
                    query += ', '
                query += '%s'
            query += ')'
            try:
                cur.execute(query, attainment_average)
            except:
                conn.rollback()
                messagebox.showerror("error", 'unexpected error occurred')
                return
            conn.commit()
        #             messagebox.showinfo("done", f"calculated {attainment_average}")
        else:
            try:
                cur.execute(
                    f'select * from `stud_online_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res_et = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No student online extra test marks data present.\nFill it first")
                log.exception(e)
                return
            else:
                if len(res_et) == 0:
                    messagebox.showwarning("Error", "No student online extra test data present.\nFill it first")
                    return

            mapped_co = []
            cur.execute(
                f'select * from `stud_online_extra_test_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
            for i in range(len(res)):
                mapped_co.append(res[i][0])

            threshold_marks = round(values[category] * (threshold / 100))
            stud_count = len(res_et)
            stud_above_threshold = 0
            stud_attempted = 0
            for i in range(len(res_et)):
                if res_et[i][1] is not None:
                    stud_attempted += 1
                    if res_et[i][1] >= threshold_marks:
                        stud_above_threshold += 1

            attainment_per = round((stud_above_threshold / stud_attempted) * 100, 3)
            attainment_level = 0
            if attainment_per >= 70:
                attainment_level = 3
            elif attainment_per >= 60:
                attainment_level = 2
            elif attainment_per >= 50:
                attainment_level = 1

            attainment_average = [0 for _ in range(values['no_of_co'])]
            for i in range(len(mapped_co)):
                attainment_average[ord(mapped_co[i]) - 97] = attainment_level

            query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
            for i in range(values['no_of_co']):
                if i != 0:
                    query += ', '
                query += '%s'
            query += ')'
            try:
                cur.execute(query, attainment_average)
            except:
                conn.rollback()
                messagebox.showerror("error", 'unexpected error occurred')
                return
            conn.commit()
        pass

    elif category == 'term_work':
        try:
            cur.execute(
                f'select enrollment_no,{category} from `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res_tw = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error", "No student term work marks data present.\nFill it first")
            log.exception(e)
            return
        else:
            if len(res_tw) == 0:
                messagebox.showwarning("Error", "No student term work marks data present.\nFill it first")
                return

        max_marks_arr = [0 for _ in range(values['no_of_co'])]
        practical_weightage = []
        co_wise_experiments = []
        cur.execute(
            f'select * from co_wise_experiments_{values["course_abbr"]}')
        res = cur.fetchall()
        for i in range(values['no_of_co']):
            co_wise_experiments.append(res[0][i + 1])

        for i in range(values['no_of_co']):
            weightage = (co_wise_experiments[i] / values['no_of_pr']) * 100
            practical_weightage.append(weightage)

        for i in range(values['no_of_co']):
            maximum = values[category] * (practical_weightage[i] / 100)
            max_marks_arr[i] = maximum

        threshold_marks = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            threshold_marks[i] = max_marks_arr[i] * (threshold / 100)

        stud_attempted = [0 for _ in range(values['no_of_co'])]
        stud_above_threshold = [0 for _ in range(values['no_of_co'])]
        for i in range(len(res_tw)):
            for j in range(values['no_of_co']):
                if res_tw[i][1] is not None and res_tw[i][1] != 'AB':
                    stud_attempted[j] += 1
                    mark = res_tw[i][1] * (practical_weightage[j] / 100)
                    if mark >= threshold_marks[j]:
                        stud_above_threshold[j] += 1

        attainment_per = []
        for i in range(values['no_of_co']):
            per = (stud_above_threshold[i] / stud_attempted[i]) * 100
            attainment_per.append(per)

        attainment_level = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            attainment_level[i] = 3 if attainment_per[i] >= 70 else 2 if attainment_per[i] >= 60 else 1 if \
                attainment_per[i] >= 50 else 0

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, attainment_level)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()
    #         messagebox.showinfo("done", f"calculated {attainment_level}")

    elif category == 'mcq_ass':
        try:
            cur.execute(
                f'select * from `stud_{category}_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res_mcq = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error", "No student MCQ/Assignment marks data present.\nFill it first")
            log.exception(e)
            return
        else:
            if len(res_mcq) == 0:
                messagebox.showwarning("Error", "No student MCQ/Assignment marks data present.\nFill it first")
                return

        max_marks = values[category]
        threshold_marks = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            threshold_marks[i] = max_marks * (threshold / 100)

        stud_attempted = [0 for _ in range(values['no_of_co'])]
        stud_above_threshold = [0 for _ in range(values['no_of_co'])]

        for i in range(len(res_mcq)):
            for j in range(values['no_of_co']):
                if res_mcq[i][j + 1] is not None and res_mcq[i][j + 1] != 'AB':
                    stud_attempted[j] += 1
                    if res_mcq[i][j + 1] >= threshold_marks[j]:
                        stud_above_threshold[j] += 1

        attainment_per = []
        for i in range(values['no_of_co']):
            per = (stud_above_threshold[i] / stud_attempted[i]) * 100
            attainment_per.append(per)

        attainment_level = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            attainment_level[i] = 3 if attainment_per[i] >= 70 else 2 if attainment_per[i] >= 60 else 1 if \
                attainment_per[i] >= 50 else 0

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, attainment_level)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()
    #         messagebox.showinfo("done", f"calculated {attainment_level}")

    elif category == 'course_exit':
        try:
            cur.execute(
                f'select * from `stud_{category}_result_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error", "No student course exit data present.\nFill it first")
            log.exception(e)
            return
        else:
            if len(res) == 0:
                messagebox.showwarning("Error", "No student course exit data present.\nFill it first")
                return

        stud_attempted = [0 for _ in range(values['no_of_co'])]
        for i in range(5):
            for j in range(values['no_of_co']):
                stud_attempted[j] += res[i][j + 1]

        attainment_per = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            per = 0
            for j in range(5):
                per += (res[j][0] * res[j][i + 1])
            attainment_per[i] = (per / (stud_attempted[i] * 5)) * 100

        attainment_level = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            attainment_level[i] = 3 if attainment_per[i] >= 70 else 2 if attainment_per[i] >= 60 else 1 if \
                attainment_per[i] >= 50 else 0

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, attainment_level)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()
        # messagebox.showinfo("done", f"calculated {attainment_level} ")

    elif category == 'total_internal':
        count = 0
        internal_attainment_sum = [0 for _ in range(values['no_of_co'])]
        course_type = values['course_type']
        if course_type['class_test']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_class_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No class test attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error",
                                           "No student class test attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                internal_attainment_sum[i] += res[0][i]

        if course_type['extra_test']:
            try:
                cur.execute(
                    f'select * from `attainment_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No extra test attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No extra test attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                internal_attainment_sum[i] += res[0][i]

        if course_type['term_work']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_term_work_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No term work attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No term work attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                internal_attainment_sum[i] += res[0][i]

        if course_type['micro_project']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_micro_project_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No micro_project attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No micro project attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                internal_attainment_sum[i] += res[0][i]

        if course_type['mcq_ass']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_mcq_ass_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No MCQ/assignment attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No MCQ/Assignment attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                internal_attainment_sum[i] += res[0][i]

        internal_attainment_avg = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            internal_attainment_avg[i] = internal_attainment_sum[i] / count

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, internal_attainment_avg)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()

        labels = ['Category']
        for i in range(values['no_of_co']):
            labels.append(f'CO {chr(97 + i)}')

        val = []
        v = []
        for i in course_type:
            if course_type[i] and (i != 'ese_th' and i != 'ese_pr'):
                try:
                    cur.execute(
                        f'select * from `attainment_{i}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                except Exception:
                    messagebox.showwarning('Error', "Error occurred")
                    return
                v = list(cur.fetchall()[0])
                v = ['-' if x == 0 else x for x in v]
                v.insert(0, i.upper().replace('_', ' '))
                val.append(v)
        internal_attainment_avg.insert(0, 'Average :')
        val.append(['  ' for _ in v])
        val.append(internal_attainment_avg)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=(None, 14))
        style.configure("Treeview", font=(None, 11), bordercolor="#000000")

        table = ttk.Treeview(master=frame,
                             height=len(val),
                             columns=labels,
                             selectmode='browse',
                             show='headings')

        table["padding"] = (0, 100)

        for i in range(len(labels)):
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                wid = round(wid * 1.5)
            table.column(f"#{i + 1}", anchor="c", minwidth=wid - 10,
                         width=wid - 10)
        for i in labels:
            table.heading(i, text=i)
        for i in val:
            table.insert('', END, values=i)

        table.grid(row=1, column=0, rowspan=2, padx=(10, 10), pady=10)

    elif category == 'total_external':
        count = 0
        external_attainment_sum = [0 for _ in range(values['no_of_co'])]
        course_type = values['course_type']

        if course_type['ese_th']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_ese_th_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No ESE Theory attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No ESE Theory attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                external_attainment_sum[i] += res[0][i]

        if course_type['ese_pr']:
            count += 1
            try:
                cur.execute(
                    f'select * from `attainment_ese_pr_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                res = cur.fetchall()
            except Exception as e:
                messagebox.showwarning("Error", "No ESE Practical attainment data present.\nCalculate it first")
                log.exception(e)
                return
            else:
                if len(res) == 0:
                    messagebox.showwarning("Error", "No ESE Practical attainment data present.\nCalculate it first")
                    return

            for i in range(values['no_of_co']):
                external_attainment_sum[i] += res[0][i]

        external_attainment_avg = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            external_attainment_avg[i] = external_attainment_sum[i] / count

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, external_attainment_avg)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()
        # messagebox.showinfo('calculated', f'Final external = {external_attainment_avg}')
        labels = ['Category']
        for i in range(values['no_of_co']):
            labels.append(f'CO {chr(97 + i)}')

        val = []
        v = []
        for i in course_type:
            if course_type[i] and (i == 'ese_th' or i == 'ese_pr'):
                try:
                    cur.execute(
                        f'select * from `attainment_{i}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
                except Exception:
                    messagebox.showwarning('Error', "Error occurred")
                    return
                v = list(cur.fetchall()[0])
                v = ['-' if x == 0 else x for x in v]
                v.insert(0, i.upper().replace('_', ' '))
                val.append(v)
        external_attainment_avg.insert(0, 'Average :')
        val.append(['  ' for _ in v])
        val.append(external_attainment_avg)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=(None, 14))
        style.configure("Treeview", font=(None, 11), bordercolor="#000000")

        table = ttk.Treeview(master=frame,
                             height=len(val),
                             columns=labels,
                             selectmode='browse',
                             show='headings')

        table["padding"] = (0, 100)

        for i in range(len(labels)):
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                wid = round(wid * 1.5)
            table.column(f"#{i + 1}", anchor="c", minwidth=wid - 10,
                         width=wid - 10)
        for i in labels:
            table.heading(i, text=i)
        for i in val:
            table.insert('', END, values=i)

        table.grid(row=1, column=0, rowspan=2, padx=(10, 10), pady=10)
    elif category == 'final_co':
        try:
            cur.execute(
                f'select * from `attainment_total_internal_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res1 = cur.fetchall()
            cur.execute(
                f'select * from `attainment_total_external_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res2 = cur.fetchall()
            cur.execute(
                f'select * from `attainment_course_exit_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res3 = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error",
                                   "Total internal/external or course exit attainment data is not present.\nCalculate it first")
            log.exception(e)
            return
        else:
            if len(res1) == 0 or len(res2) == 0 or len(res3) == 0:
                messagebox.showwarning("Error",
                                       "Total internal/external or course exit attainment data is not present.\nCalculate it first")
                return

        direct_attainment_avg = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            direct_attainment_avg[i] = (res1[0][i] + res2[0][i]) / 2

        indirect_attainment_avg = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            indirect_attainment_avg[i] = res3[0][i]

        final_co_attainment = [0 for _ in range(values['no_of_co'])]
        for i in range(values['no_of_co']):
            final_co_attainment[i] = round((direct_attainment_avg[i] * 0.8) + \
                                           (indirect_attainment_avg[i] * 0.2), 3)

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(values['no_of_co']):
            if i != 0:
                query += ', '
            query += '%s'
        query += ')'
        try:
            cur.execute(query, final_co_attainment)
        except:
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred')
            return
        conn.commit()
        # messagebox.showinfo('calculated',
        #                     f'Direct {direct_attainment_avg}\nIndirect {indirect_attainment_avg}\nFinal CO Attainment = {final_co_attainment}')

        style = ttk.Style()
        style.configure("Treeview.Heading", font=(None, 14))
        style.configure("Treeview", font=(None, 11), bordercolor="#000000")

        labels = ['Direct']
        for i in range(values['no_of_co']):
            labels.append(f'CO {chr(97 + i)}')
        internal = ['Internal']
        internal.extend(res1[0])
        external = ['External']
        external.extend(res2[0])
        direct = ['Direct\nAttainment']
        direct.extend(direct_attainment_avg)
        exit = ['Course\nExit']
        exit.extend(res3[0])
        indirect = ['Indirect\nAttainment']
        indirect.extend(indirect_attainment_avg)
        per_direct = ['80% Direct']
        per_direct.extend([round(i * 0.8, 2) for i in direct_attainment_avg])
        per_indirect = ['20% Indirect']
        per_indirect.extend([round(i * 0.2, 2) for i in indirect_attainment_avg])
        final_co = ['Final Attainment']
        final_co.extend(final_co_attainment)

        title_label = CTkLabel(frame, text=f'Final CO Attainment', font=(None, 20), text_color='#101010')
        title_label.grid(row=0, column=0, columnspan=2, pady=10)

        table1 = ttk.Treeview(master=frame,
                              height=4,
                              columns=labels,
                              selectmode='browse',
                              show='headings', padding=(10, 20))

        for i in range(len(labels)):
            a = 'c'
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                a = 'w'
                wid = round(wid * 1.3)
            table1.column(f"#{i + 1}", anchor=a, minwidth=wid - 10,
                          width=wid - 10)
        for i in labels:
            table1.heading(i, text=i)
        table1.insert('', END, values=internal)
        table1.insert('', END, values=external)
        table1.insert('', END, values=['  ' for _ in internal])
        table1.insert('', END, values=direct)
        table1.grid(row=1, column=0, rowspan=2, padx=(10, 10), pady=10)

        labels[0] = 'Indirect'
        table2 = ttk.Treeview(master=frame,
                              height=3,
                              columns=labels,
                              selectmode='browse',
                              show='headings', padding=(10, 20))

        for i in range(len(labels)):
            a = 'c'
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                a = 'w'
                wid = round(wid * 1.3)
            table2.column(f"#{i + 1}", anchor=a, minwidth=wid - 10,
                          width=wid - 10)
        for i in labels:
            table2.heading(i, text=i)
        table2.insert('', END, values=exit)
        table2.insert('', END, values=['  ' for _ in internal])
        table2.insert('', END, values=indirect)
        table2.grid(row=3, column=0, rowspan=2, padx=(10, 10), pady=10)

        labels[0] = 'Assessment'
        table3 = ttk.Treeview(master=frame,
                              height=4,
                              columns=labels,
                              selectmode='browse',
                              show='headings', padding=(10, 20))

        for i in range(len(labels)):
            a = 'c'
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                a = 'w'
                wid = round(wid * 1.45)
            table3.column(f"#{i + 1}", anchor=a, minwidth=wid - 10,
                          width=wid - 10)
        for i in labels:
            table3.heading(i, text=i)
        table3.insert('', END, values=per_direct)
        table3.insert('', END, values=per_indirect)
        table3.insert('', END, values=['  ' for _ in internal])
        table3.insert('', END, values=final_co)
        table3.grid(row=5, column=0, rowspan=2, padx=(10, 10), pady=10)

        labels = [f'CO {chr(97 + i)}' for i in range(values['no_of_co'])]
        val = final_co_attainment

        fig, ax = plt.subplots(figsize=((frame_width // 2) // 100 - 0.3, (frame_height // 200) + 0.4))
        ax.bar(labels, val)
        ax.set_ylabel('Attainment Level')
        ax.set_xlabel('Course Outcomes')
        ax.set_ylim(0, 5)
        ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=1, rowspan=3, column=1, pady=10)
        plt.close(fig)

        if sum(val) != 0:
            pie_fig, pie_ax = plt.subplots(figsize=((frame_width // 2) // 100 - 0.3, (frame_height // 200) + 0.4))
            pie_ax.pie(val, labels=labels, autopct='%.1f%%', shadow=True)

            pie_ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

            pie_canvas = FigureCanvasTkAgg(pie_fig, master=frame)
            pie_canvas.get_tk_widget().grid(row=4, rowspan=3, column=1)
            plt.close(pie_fig)
        final_avg = round(sum(final_co_attainment) / len(final_co_attainment), 2)
        final_avg_label = CTkLabel(master=frame, text=f'Final CO Average : {final_avg}', font=(None, 15),
                                   text_color='#101010')
        final_avg_label.grid(row=9, column=0, columnspan=2, pady=10)

    elif category == 'po_pso':
        try:
            cur.execute(
                f'select * from `attainment_final_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')
            res1 = cur.fetchall()
            cur.execute(
                f'select * from `co_po_average_{values["course_abbr"]}`')
            po_pso_field_names = [i[0] for i in cur.description]
            res2 = cur.fetchall()
        except Exception as e:
            messagebox.showwarning("Error",
                                   "Final CO attainment or CO-PO mapping data is not present.\nCalculate it first")
            log.exception(e)
            return
        else:
            if len(res1) == 0 or len(res2) == 0:
                messagebox.showwarning("Error",
                                       "Final CO attainment or CO-PO mapping data is not present.\nCalculate it first")
                return

        final_co_average = 0
        for i in range(values['no_of_co']):
            final_co_average += res1[0][i]
        final_co_average /= values['no_of_co']
        # print(final_co_average,po_pso_field_names)
        num_po_pso = len(po_pso_field_names) - 1
        po_pso_avg = [0 for i in range(num_po_pso)]
        for i in range(num_po_pso):
            po_pso_avg[i] = res2[0][i + 1]

        po_pso_attainment = [0 for _ in range(num_po_pso)]
        for i in range(num_po_pso):
            if po_pso_avg[i] is None or po_pso_avg[i] == 0:
                po_pso_attainment[i] = None
            else:
                po_pso_attainment[i] = (final_co_average * po_pso_avg[i]) / 3

        cur.execute(f'select num_po,num_pso from programs where program_code = "{program_code}"')
        res = cur.fetchall()
        num_po = res[0][0]
        num_pso = res[0][1]
        cur.execute(
            f'DROP TABLE IF EXISTS `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')

        query = f'CREATE TABLE IF NOT EXISTS `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`('
        for i in range(num_po):
            if i != 0:
                query += ','
            query += f' PO{(i + 1)} float(5)'
        for i in range(num_pso):
            query += f', PSO{(i + 1)} float(5)'
        query += ')'

        cur.execute(query)

        query = f'insert into `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values ('
        for i in range(num_po + num_pso):
            if i != 0:
                query += ','
            query += '%s'
        query += ')'
        # print(query, po_pso_attainment)
        try:
            cur.execute(query, po_pso_attainment)
        except Exception as e:
            log.exception(e)
            conn.rollback()
            messagebox.showerror("error", 'unexpected error occurred1164')
            return
        conn.commit()
        # messagebox.showinfo('calculated', f'PO-PSO Attainment = {po_pso_attainment}')

        cur.execute(
            f'select * from `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')

        labels = [i[0].replace('_', ' ').upper() for i in cur.description]
        labels2 = labels.copy()
        cur.fetchall()
        val = po_pso_avg
        for i in range(len(val)):
            if val[i] is None:
                val[i] = '-'

        labels.insert(0, 'PO-PSO')
        val.insert(0, 'Average : ')

        style = ttk.Style()
        style.configure("Treeview.Heading", font=(None, 14))
        style.configure("Treeview", font=(None, 11), bordercolor="#000000")

        title_label = CTkLabel(frame, text='PO-PSO Attainment', font=(None, 20), text_color='#101010')
        title_label.grid(row=0, column=0, columnspan=10, pady=10)

        table1 = ttk.Treeview(master=frame,
                              height=0,
                              columns=['a', 'b'],
                              selectmode='browse',
                              show='headings', padding=(10, 10))

        table1.column("#1", anchor='c', minwidth=210, width=210)
        table1.column("#2", anchor='c', minwidth=50, width=50)

        table1.heading('a', text='Average CO Attainment')
        table1.heading('b', text=f'{round(final_co_average, 2)}')
        table1.grid(row=1, column=0, columnspan=3, padx=(10, 10), pady=10)

        table2 = ttk.Treeview(master=frame,
                              height=1,
                              columns=labels,
                              selectmode='browse',
                              show='headings', padding=(10, 10))

        for i in range(len(labels)):
            a = 'c'
            wid = int(frame_width // 14)
            if i == 0:
                a = 'w'
                wid = int((wid * 1.3) // 1)
            table2.column(f"#{i + 1}", anchor=a, minwidth=wid - 10,
                          width=wid - 10)
        for i in labels:
            table2.heading(i, text=i)
        table2.insert('', END, values=val)
        table2.grid(row=1, column=3, columnspan=7, padx=(10, 10), pady=10)

        heading_label = CTkLabel(frame, text='Direct PO-PSO Attainment', font=(None, 15), text_color='#101010')
        heading_label.grid(row=2, column=0, columnspan=10, pady=(20, 0))

        val = []
        val2 = []
        for i in po_pso_attainment:
            if i is None:
                val.append('-')
                val2.append(0)
            else:
                val.append(round(i, 2))
                val2.append(round(i, 2))

        table3 = ttk.Treeview(master=frame,
                              height=1,
                              columns=labels2,
                              selectmode='browse',
                              show='headings', padding=(10, 10))

        for i in range(len(labels2)):
            wid = int(frame_width // 14)
            table3.column(f"#{i + 1}", anchor='c', minwidth=wid - 10,
                          width=wid - 10)

        for i in labels2:
            table3.heading(i, text=i)
        table3.insert('', END, values=val)
        table3.grid(row=3, column=0, columnspan=10, padx=(10, 10), pady=(0, 10))

        fig, ax = plt.subplots(figsize=((frame_width // 2) // 100, (frame_height // 200) + 0.5))
        ax.bar(labels2, val2)
        ax.set_ylabel('Attainment Level')
        ax.set_xlabel('Course Outcomes')
        ax.set_ylim(0, 5)
        ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=4, column=0, columnspan=5, padx=10, pady=10)
        plt.close(fig)

        if sum(val2) != 0:
            pie_fig, pie_ax = plt.subplots(figsize=((frame_width // 2) // 100, (frame_height // 200) + 0.5))
            pie_ax.pie(val2, labels=labels2, autopct='%.1f%%', shadow=True)

            pie_ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

            pie_canvas = FigureCanvasTkAgg(pie_fig, master=frame)
            pie_canvas.get_tk_widget().grid(row=4, column=5, columnspan=5)
            plt.close(pie_fig)

    cur.execute(
        f'select * from `attainment_{category}_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`')

    labels = [i[0].replace('_', ' ').upper() for i in cur.description]
    res1 = cur.fetchall()
    val = [0 for _ in range(len(labels))]
    for i in range(len(labels)):
        if res1[0][i] is None:
            val[i] = 0
        else:
            val[i] = round(res1[0][i], 2)

    tb_val = []
    for i in val:
        if i == 0:
            tb_val.append('-')
        else:
            tb_val.append(i)

    if category != 'total_internal' and category != 'total_external' and category != 'final_co' and category != 'po_pso':
        style = ttk.Style()
        style.configure("Treeview.Heading", font=(None, 14))
        style.configure("Treeview", font=(None, 11), bordercolor="#000000")

        table = ttk.Treeview(master=frame,
                             height=1,
                             columns=labels,
                             selectmode='browse',
                             show='headings', padding=(10, 10))

        for i in range(len(labels)):
            wid = round((frame_width // 2) // len(labels))
            if i == 0:
                wid = round(wid * 1.3)
            table.column(f"#{i + 1}", anchor='c', minwidth=wid - 10,
                         width=wid - 10)
        for i in labels:
            table.heading(i, text=i)
        table.insert('', END, values=tb_val)
        table.grid(row=1, column=0, rowspan=2, padx=(10, 10), pady=10)

    if category != 'final_co' and category != 'po_pso':
        title_label = CTkLabel(frame, text=f'{category.replace("_", " ").capitalize()} Attainment', font=(None, 20),
                               text_color='#101010')
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        fig, ax = plt.subplots(figsize=((frame_width // 2) // 100 - 0.5, (frame_height // 200) + 0.5))
        ax.bar(labels, val)
        ax.set_ylabel('Attainment Level')
        ax.set_xlabel('Course Outcomes')
        ax.set_ylim(0, 5)
        ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=1, column=1, padx=10, pady=10)
        plt.close(fig)

        if sum(val) != 0:
            pie_fig, pie_ax = plt.subplots(figsize=((frame_width // 2) // 100 - 0.5, (frame_height // 200) + 0.5))
            pie_ax.pie(val, labels=labels, autopct='%.1f%%', shadow=True)

            pie_ax.set_title(category.replace('_', ' ').upper() + ' Attainment')

            pie_canvas = FigureCanvasTkAgg(pie_fig, master=frame)
            pie_canvas.get_tk_widget().grid(row=2, column=1)
            plt.close(pie_fig)

    if category != 'course_exit' and category != 'total_internal' and category != 'total_external' and category != 'final_co' and category != 'po_pso':
        update_threshold_btn = CTkButton(frame, text='Update Threshold', command=update_threshold)
        update_threshold_btn.place(relx=0.02, rely=0.03)
        threshold_label = CTkLabel(frame, text=f'Threshold : {threshold}%', font=(None, 15), text_color='#101010')
        threshold_label.place(relx=0.02, rely=0.12)
    conn.close()
