import pandas as p
import mysql.connector as mc
from customtkinter import filedialog
from tkinter import messagebox
import logging as log


class ReadTemplate:
    def __init__(self):
        log.basicConfig(filename='logs.log',
                        filemode='a',
                        format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S',
                        level=log.NOTSET)


    def read_students(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        values = get_sub_details(course_code, staff_uname)
        sheet = p.read_excel(file_path, header=7)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        if len(sheet_dict[head[0]]) == 0:
            messagebox.showwarning('Error', 'Can not insert blank data')
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        try:
            query = f'DROP TABLE IF EXISTS `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` (enrollment_no bigint(15) NOT NULL,roll_no int(11) DEFAULT NULL,student_name varchar(100) DEFAULT NULL,`scheme` varchar(1) DEFAULT NULL,`semester` int(11) DEFAULT NULL,PRIMARY KEY (`enrollment_no`),UNIQUE KEY `roll_no` (`roll_no`))'
        cur.execute(query)

        query = f'insert into `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s,%s,%s,%s)'

        for i in sheet_dict[head[1]]:
            try:
                val = [sheet_dict['Enrollment No'][i], sheet_dict['Roll No'][i],
                       sheet_dict['Name of Student'][i].strip(),
                       values["scheme"], values["semester"]]
                cur.execute(query, val)
            except Exception as e:
                messagebox.showwarning("Error", 'Incorrect File data')
                conn.rollback()
                log.exception(e, 47)
                return False
        conn.commit()
        print("done")
        return True

    def read_co_po_mapping(course_code, program_code):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        values = get_sub_details(course_code, program_code=program_code)

        sheet = p.read_excel(file_path, header=7)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        try:
            query = f'DROP TABLE IF EXISTS `co_po_mapping_{values["course_abbr"]}`'
            cur.execute(query)
        except Exception:
            pass

        cur.execute(f'select num_po,num_pso from programs where program_code = "{program_code}"')
        res = cur.fetchall()
        num_po = res[0][0]
        num_pso = res[0][1]

        query = f'CREATE TABLE IF NOT EXISTS `co_po_mapping_{values["course_abbr"]}` (CO varchar(5) primary key not null'
        for i in range(num_po):
            query += f', PO{(i + 1)} float(5)'
        for i in range(num_pso):
            query += f', PSO{(i + 1)} float(5)'
        query += ')'
        try:
            cur.execute(query)
        except Exception as e:
            log.exception(e)
            conn.rollback()
            messagebox.showerror('Error', 'Error')
            pass

        query = f'insert into `co_po_mapping_{values["course_abbr"]}` values (%s'
        for i in range(num_po + num_pso):
            query += ', %s'
        query += ')'

        for i in range(values["no_of_co"]):
            val = ["CO " + chr(97 + i)]
            try:
                for j in range(num_po):
                    cell_value = sheet_dict[f'PO{(j + 1)}'][i]
                    if str(cell_value) == 'nan' or str(cell_value) == '-':
                        val.append(None)
                    else:
                        val.append(cell_value)

                for j in range(num_pso):
                    cell_value = sheet_dict[f'PSO{(j + 1)}'][i]
                    if str(cell_value) == 'nan' or str(cell_value) == '-':
                        val.append(None)
                    else:
                        val.append(cell_value)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning("Error", 'Incorrect data in file')
            try:
                cur.execute(query, val)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showerror('Error', 'Error')
                return False

        try:
            query = f'DROP TABLE IF EXISTS `co_po_average_{values["course_abbr"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `co_po_average_{values["course_abbr"]}` (course_code varchar(5) primary key not null'
        for i in range(num_po):
            query += f', PO{(i + 1)} float(5)'
        for i in range(num_pso):
            query += f', PSO{(i + 1)} float(5)'
        query += ')'
        try:
            cur.execute(query)
        except Exception as e:
            log.exception(e)
            messagebox.showerror('Error', 'Error')
            conn.rollback()
            pass

        avg = [0 for i in range(num_po + num_pso)]
        cur.execute(f'select * from `co_po_mapping_{values["course_abbr"]}`')
        res = cur.fetchall()

        count_cols = [0 for i in range(num_po + num_pso)]
        for i in range(num_po + num_pso):
            for j in range(values['no_of_co']):
                if res[j][i + 1] is not None:
                    avg[i] += res[j][i + 1]
                    count_cols[i] += 1

        for i in range(num_po + num_pso):
            if avg[i] == 0:
                avg[i] = None
            else:
                avg[i] = round(avg[i] / count_cols[i], 3)

        val = [course_code]
        val.extend(avg)
        query = f'insert into `co_po_average_{values["course_abbr"]}` values (%s'
        for i in range(num_po + num_pso):
            query += ', %s'
        query += ')'

        try:
            cur.execute(query, val)
        except Exception as e:
            log.exception(e)
            conn.rollback()
            messagebox.showerror('Error', 'Error')
            return False
        conn.commit()
        print("done")
        return True

    def read_marks(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=8)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        if len(sheet_dict[head[0]]) == 0:
            messagebox.showwarning('Error', 'Can not insert blank data')
            return False

        try:
            query = f'DROP TABLE IF EXISTS `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass
        try:
            query = f'DROP TABLE IF EXISTS `stud_mcq_ass_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass
        try:
            query = f'DROP TABLE IF EXISTS `stud_term_work_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        num_cols = 0
        limit_arr = []

        query = f'CREATE TABLE IF NOT EXISTS `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
        sub_type = values["course_type"]
        if sub_type["ese_th"]:
            query += ' ,ese_th int(10)'
            limit_arr.append(values["ese_th"])
            num_cols += 1
        if sub_type["ese_pr"]:
            query += ' ,ese_pr int(10)'
            limit_arr.append(values["ese_pr"])
            num_cols += 1
        if sub_type["term_work"]:
            query += ' ,term_work int(10)'
            limit_arr.append(values["term_work"])
            num_cols += 1
        if sub_type["micro_project"]:
            query += ' ,micro_project int(10)'
            limit_arr.append(values["micro_project"])
            num_cols += 1
        
        query += ')'
        cur.execute(query)

        query = f'insert into `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
        for i in range(num_cols):
            query += " ,%s"
        query += ')'
        for i in range(len(sheet_dict[head[0]])):
            try:
                val = [sheet_dict['Enrollment No'][i]]
                for j in range(num_cols):
                    value = sheet.iloc[i, 4 + j]
                    if value != 'AB':
                        if value > limit_arr[j]:
                            messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                            conn.rollback()
                            return False
                        val.append(int(value))
                    else:
                        val.append(None)
            except Exception as e:
                log.exception(e)
                messagebox.showwarning('Error', 'Incorrect file data')
                conn.rollback()
                return
            try:
                cur.execute(query, val)
            except Exception as e:
                log.exception(e)
                messagebox.showerror('Error', 'Error')
                conn.rollback()
                return False

        if sub_type["mcq_ass"]:
            query = f'CREATE TABLE IF NOT EXISTS `stud_mcq_ass_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` (enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            for i in range(values["no_of_co"]):
                query += f" ,CO_{chr(97 + i)} int(10)"
            query += ')'

            cur.execute(query)

            query = f'insert into `stud_mcq_ass_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
            for i in range(values["no_of_co"]):
                query += " ,%s"
            query += ')'

            limit = values["mcq_ass"]
            for i in range(len(sheet_dict[head[0]])):
                try:
                    val = [sheet_dict['Enrollment No'][i]]
                    for j in range(values["no_of_co"]):
                        value = sheet.iloc[i, 4 + num_cols + j]
                        if value != 'AB':
                            if value > limit:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                conn.rollback()
                                return False
                            val.append(int(value))
                        else:
                            val.append(None)
                except Exception as e:
                    log.exception(e)
                    conn.rollback()
                    messagebox.showwarning('Error', 'Incorrect file data')
                    return
                try:
                    cur.execute(query, val)
                except Exception as e:
                    log.exception(e)
                    conn.rollback()
                    messagebox.showerror('Error', 'Error')
                    return False

        if sub_type["term_work"]:
            query = f'select enrollment_no,term_work from `stud_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
            res = cur.fetchall()

            query = f'CREATE TABLE IF NOT EXISTS `stud_term_work_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` (enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            for i in range(values["no_of_co"]):
                query += f" ,CO_{chr(97 + i)} int(10)"
            query += ')'
            cur.execute(query)

            query = f'select * from co_wise_experiments_{values["course_abbr"]}'
            cur.execute(query)
            experiments_res = cur.fetchall()[0]
            mapped_pr = []
            for i in range(1, 1 + values["no_of_co"]):
                mapped_pr.append(experiments_res[i])

            co_wise_pr_weightage = []
            for i in range(values["no_of_co"]):
                co_weightage = (mapped_pr[i] / values["no_of_pr"]) * 100
                co_wise_pr_weightage.append(round(co_weightage))

            query = f'insert into `stud_term_work_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s '
            for i in range(values["no_of_co"]):
                query += " ,%s"
            query += ')'
            for i in range(len(res)):
                val = [res[i][0]]
                for j in range(values["no_of_co"]):
                    weightage = (res[i][1] * co_wise_pr_weightage[j]) / 100
                    val.append(round(weightage, 2))
                try:
                    cur.execute(query, val)
                except:
                    messagebox.showerror("error", 'error while inserting')
                    conn.rollback()
                    return False

        conn.commit()
        print("done")
        return True

    def read_class_test_1(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=11)

        co_Q1 = []
        co_Q2 = []

        for i in range(16):
            try:
                if i < 8:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q1.append(co.strip())
                else:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q2.append(co.strip())
            except Exception as e:
                log.exception(e)
                messagebox.showwarning('Error', 'Incorrect file data at CO')
                conn.rollback()
                return

        num_Q1 = len(co_Q1)
        num_Q2 = len(co_Q2)

        try:
            query = f'DROP TABLE IF EXISTS `num_question_ct1_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `num_question_ct1_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(question varchar(10) Primary Key not Null,Count int(5))'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `num_question_ct1_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'
        val = ['Q1', num_Q1]
        try:
            cur.execute(query, val)
            val = ['Q2', num_Q2]
            cur.execute(query, val)
        except Exception as e:
            log.exception(e)
            messagebox.showerror('Error', 'Error')
            conn.rollback()
            return False

        sheet = p.read_excel(file_path, header=12)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        if len(sheet_dict[head[0]]) == 0:
            messagebox.showwarning('Error', 'Can not insert blank data')
            return False

        val_q1 = [[None for j in range(num_Q1)] for i in range(len(sheet_dict[head[0]]))]
        val_q2 = [[None for j in range(num_Q2)] for i in range(len(sheet_dict[head[0]]))]

        for i in range(16):
            try:
                if i < num_Q1:
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 2:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                return False
                            else:
                                val_q1[j][i] = float(cell_value)

                elif i in range(8, 8 + num_Q2):
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 4:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                return False
                            else:
                                val_q2[j][i - 8] = float(cell_value)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        try:
            query = f'DROP TABLE IF EXISTS `stud_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception as e:
            messagebox.showerror('Error', 'Error')
            log.exception(e)
            conn.rollback()
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
        for i in range(num_Q1):
            query += f', Q1_{i + 1}_CO_' + co_Q1[i] + ' int(10)'
        for i in range(num_Q2):
            query += f', Q2_{i + 1}_CO_' + co_Q2[i] + ' int(10)'
        query += ')'

        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `stud_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
        for i in range(num_Q1 + num_Q2):
            query += ',%s'
        query += ')'

        for i in range(len(sheet_dict[head[0]])):
            val = [sheet_dict['Enrollment No'][i]]
            val.extend(val_q1[i])
            val.extend(val_q2[i])
            try:
                cur.execute(query, val)
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                log.exception(e)
                conn.rollback()
                return False
        conn.commit()
        print("done")
        return True

    def read_class_test_2(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=11)
        co_Q1 = []
        co_Q2 = []

        for i in range(16):
            try:
                if i < 8:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q1.append(co.strip())
                else:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q2.append(co.strip())
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data at CO')
                return

        num_Q1 = len(co_Q1)
        num_Q2 = len(co_Q2)

        try:
            query = f'DROP TABLE IF EXISTS `num_question_ct2_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `num_question_ct2_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(question varchar(10) Primary Key not Null,Count int(5))'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `num_question_ct2_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'
        val = ['Q1', num_Q1]
        try:
            cur.execute(query, val)
            val = ['Q2', num_Q2]
            cur.execute(query, val)
        except Exception as e:
            log.exception(e)
            conn.rollback()
            messagebox.showerror('Error', 'Error')
            return False

        sheet = p.read_excel(file_path, header=12)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        if len(sheet_dict[head[0]]) == 0:
            messagebox.showwarning('Error', 'Can not insert blank data')
            return False

        val_q1 = [[None for j in range(num_Q1)] for i in range(len(sheet_dict[head[0]]))]
        val_q2 = [[None for j in range(num_Q2)] for i in range(len(sheet_dict[head[0]]))]

        for i in range(16):
            try:
                if i < num_Q1:
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 2:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                return False
                            else:
                                val_q1[j][i] = float(cell_value)

                elif i in range(8, 8 + num_Q2):
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 4:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                return False
                            else:
                                val_q2[j][i - 8] = float(cell_value)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        try:
            query = f'DROP TABLE IF EXISTS `stud_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
        for i in range(num_Q1):
            query += f', Q1_{i + 1}_CO_' + co_Q1[i] + ' int(10)'
        for i in range(num_Q2):
            query += f', Q2_{i + 1}_CO_' + co_Q2[i] + ' int(10)'
        query += ')'

        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `stud_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
        for i in range(num_Q1 + num_Q2):
            query += ',%s'
        query += ')'

        for i in range(len(sheet_dict[head[0]])):
            val = [sheet_dict['Enrollment No'][i]]
            val.extend(val_q1[i])
            val.extend(val_q2[i])
            try:
                cur.execute(query, val)
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                log.exception(e)
                conn.rollback()
                return False
        conn.commit()
        print("done")
        return True

    def read_extra_test(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False
        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=11)
        co_Q1 = []
        co_Q2 = []

        for i in range(16):
            try:
                if i < 8:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q1.append(co.strip())
                else:
                    cell_value = sheet.iloc[0, 4 + i]
                    if type(cell_value) is str:
                        co = cell_value
                        co_Q2.append(co.strip())
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        num_Q1 = len(co_Q1)
        num_Q2 = len(co_Q2)

        try:
            query = f'DROP TABLE IF EXISTS `num_question_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `num_question_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(question varchar(10) Primary Key not Null,Count int(5))'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            log.exception(e)
            conn.rollback()
            return False

        query = f'insert into `num_question_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'
        val = ['Q1', num_Q1]
        try:
            cur.execute(query, val)
            val = ['Q2', num_Q2]
            cur.execute(query, val)
        except Exception as e:
            log.exception(e)
            messagebox.showwarning('error', 'error occurred')
            conn.rollback()
            return False

        sheet = p.read_excel(file_path, header=12)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        if len(sheet_dict[head[0]]) == 0:
            messagebox.showwarning('Error', 'Can not insert blank data')
            return False

        val_q1 = [[None for j in range(num_Q1)] for i in range(len(sheet_dict[head[0]]))]
        val_q2 = [[None for j in range(num_Q2)] for i in range(len(sheet_dict[head[0]]))]

        for i in range(16):
            try:
                if i < num_Q1:
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 2:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")

                                return False
                            else:
                                val_q1[j][i] = float(cell_value)

                elif i in range(8, 8 + num_Q2):
                    for j in range(
                            len(sheet_dict[head[0]])):  # used sheet_dict[head[0]] because it returns all the Sr. No
                        cell_value = sheet.iloc[j, i + 4]
                        if cell_value > -1:
                            if cell_value > 4:
                                messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                                return False
                            else:
                                val_q2[j][i - 8] = float(cell_value)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        try:
            query = f'DROP TABLE IF EXISTS `stud_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
        for i in range(num_Q1):
            query += f', Q1_{i + 1}_CO_' + co_Q1[i] + ' int(10)'
        for i in range(num_Q2):
            query += f', Q2_{i + 1}_CO_' + co_Q2[i] + ' int(10)'
        query += ')'

        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `stud_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
        for i in range(num_Q1 + num_Q2):
            query += ',%s'
        query += ')'

        for i in range(len(sheet_dict[head[0]])):
            val = [sheet_dict['Enrollment No'][i]]
            val.extend(val_q1[i])
            val.extend(val_q2[i])
            try:
                cur.execute(query, val)
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                log.exception(e)
                conn.rollback()
                return False
        conn.commit()
        print("done")
        return True

    def read_online_class_test_1(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=1)
        mapped_co = []

        for i in range(8):
            try:
                cell_value = sheet.iloc[i, 6]
                if type(cell_value) is str:
                    co = cell_value
                    mapped_co.append(co.lower().strip())
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        sheet = p.read_excel(file_path, header=9)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception as e:
            log.exception(e)
            messagebox.showerror('Error', 'Error')
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_online_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`,total_marks int(10))'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
        query = f'insert into `stud_online_ct1_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'

        limit = values["extra_test"]
        for i in range(len(sheet_dict[head[0]])):
            try:
                val = [sheet_dict['Enrollment No'][i]]
                cell_value = sheet.iloc[i, 4]
                if cell_value != 'AB':
                    if cell_value > limit:
                        messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                        # print(limit)
                        # print(i, 4)
                        conn.rollback()
                        return False
                    val.append(int(cell_value))
                else:
                    val.append(None)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return
            try:
                cur.execute(query, val)
            except Exception as e:
                log.exception(e)
                messagebox.showerror('Error', 'Error')
                conn.rollback()
                return False

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_ct1_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass
        query = f'CREATE TABLE IF NOT EXISTS `stud_online_ct1_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(CO varchar(5) PRIMARY KEY NOT NULL)'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
        query = f'insert into `stud_online_ct1_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s)'
        for i in mapped_co:
            try:
                cur.execute(query, list(i))
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                conn.rollback()
                log.exception(e)
                return False

        conn.commit()
        print('done')
        return True

    def read_online_class_test_2(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=1)
        mapped_co = []

        for i in range(8):
            try:
                cell_value = sheet.iloc[i, 6]
                if type(cell_value) is str:
                    co = cell_value
                    mapped_co.append(co.lower().strip())
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return

        sheet = p.read_excel(file_path, header=9)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_online_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`,total_marks int(10))'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
        query = f'insert into `stud_online_ct2_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'

        limit = values["class_test"]
        for i in range(len(sheet_dict[head[0]])):
            try:
                val = [sheet_dict['Enrollment No'][i]]
                cell_value = sheet.iloc[i, 4]
                if cell_value != 'AB':
                    if cell_value > limit:
                        messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                        conn.rollback()
                        return False
                    val.append(int(cell_value))
                else:
                    val.append(None)
            except Exception as e:
                log.exception(e)
                messagebox.showwarning('Error', 'Incorrect file data')
                return
            try:
                cur.execute(query, val)
            except Exception as e:
                log.exception(e)
                messagebox.showerror('Error', 'Error')
                conn.rollback()
                return False

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_ct2_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass
        query = f'CREATE TABLE IF NOT EXISTS `stud_online_ct2_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(CO varchar(5) PRIMARY KEY NOT NULL)'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
        query = f'insert into `stud_online_ct2_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s)'
        for i in mapped_co:
            try:
                cur.execute(query, list(i))
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                conn.rollback()
                log.exception(e)
                return False

        conn.commit()
        print('done')
        return True

    def read_online_extra_test(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False
        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=1)
        mapped_co = []

        for i in range(8):
            try:
                cell_value = sheet.iloc[i, 6]
                if type(cell_value) is str:
                    co = cell_value
                    mapped_co.append(co.lower().strip())
            except Exception as e:
                log.exception(e)
                messagebox.showwarning('Error', 'Incorrect file data')
                conn.rollback()
                return

        sheet = p.read_excel(file_path, header=9)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_online_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(enrollment_no bigint(15) NOT NULL PRIMARY KEY references `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`,total_marks int(10))'        

        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False

        query = f'insert into `stud_online_extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s,%s)'

        limit = values["class_test"]
        for i in range(len(sheet_dict[head[0]])):
            try:
                val = [sheet_dict['Enrollment No'][i]]
                cell_value = sheet.iloc[i, 4]
                if cell_value != 'AB':
                    if cell_value > limit:
                        messagebox.showwarning("Error", "Value greater than maximum marks in sheet")
                        conn.rollback()
                        return False
                    val.append(int(cell_value))
                else:
                    val.append(None)
            except Exception as e:
                log.exception(e)
                conn.rollback()
                messagebox.showwarning('Error', 'Incorrect file data')
                return
            try:
                cur.execute(query, val)
            except Exception as e:
                log.exception(e)
                messagebox.showerror('Error', 'Error')
                conn.rollback()
                return False

        try:
            query = f'DROP TABLE IF EXISTS `stud_online_extra_test_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass
        query = f'CREATE TABLE IF NOT EXISTS `stud_online_extra_test_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(CO varchar(5) PRIMARY KEY NOT NULL)'
        try:
            cur.execute(query)
        except mc.errors.ProgrammingError:
            messagebox.showerror("Error", 'File empty or incorrect information in file')
            conn.rollback()
            return False
        query = f'insert into `stud_online_extra_test_co_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s)'
        for i in mapped_co:
            try:
                cur.execute(query, list(i))
            except mc.errors.ProgrammingError as e:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                conn.rollback()
                log.exception(e)
                return False

        conn.commit()
        print('done')
        return True

    def read_course_exit(course_code, staff_uname, info_dict):
        file_path = filedialog.askopenfilename(filetypes=[("Excel FIle", '.xlsx')], title="Select a File", )
        if file_path == '':
            return False

        conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
        cur = conn.cursor()

        values = get_sub_details(course_code, staff_uname)

        sheet = p.read_excel(file_path, header=7)
        sheet_dict = sheet.to_dict()
        head = list(sheet.columns)

        grades = [[0 for i in range(5)] for i in range(values["no_of_co"])]
        if len(sheet_dict[head[0]]) == 0:
            messagebox.showerror("Error", "File empty or incorrect information in file")
            return False

        for i in range(values["no_of_co"]):
            for j in range(len(sheet_dict[head[0]])):
                try:
                    cell_value = sheet.iloc[j, i + 4]
                    ind = abs(5 - cell_value)
                    grades[i][ind] += 1
                except Exception as e:
                    messagebox.showerror("Error", "File empty or incorrect information in file")
                    conn.rollback()
                    log.exception(e)
                    return False

        try:
            query = f'DROP TABLE IF EXISTS `stud_course_exit_result_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
            cur.execute(query)
        except Exception:
            pass

        query = f'CREATE TABLE IF NOT EXISTS `stud_course_exit_result_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`(Grade int(20) primary key not null'
        for i in range(values["no_of_co"]):
            query += ', CO_' + chr(97 + i) + ' int(5)'
        query += ')'
        cur.execute(query)

        query = f'insert into `stud_course_exit_result_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}` values (%s'
        for i in range(values["no_of_co"]):
            query += ', %s'
        query += ')'

        grade_arr = [5, 4, 3, 2, 1]
        for i in range(len(grade_arr)):
            val = [grade_arr[i]]
            for j in range(values["no_of_co"]):
                val.append(grades[j][i])

            try:
                cur.execute(query, val)
            except mc.errors.ProgrammingError:
                messagebox.showerror("Error", 'File empty or incorrect information in file')
                conn.rollback()
                return False
        conn.commit()
        print("done")
        return True


def get_sub_details(course_code, staff_uname=None, program_code=None):
    res_dict = {}
    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    if staff_uname != None:
        query = f'select staff_name,program_code from all_staffs where staff_username = "{staff_uname}"'
        cur.execute(query)
        res = cur.fetchall()
        res_dict["staff_name"] = res[0][0]
        res_dict["program_code"] = res[0][1]
    elif program_code != None:
        res_dict["program_code"] = program_code

    query = f'select * from course_details_{res_dict["program_code"]} where course_code = "{course_code}"'
    cur.execute(query)
    res = cur.fetchall()

    res_dict["course_name"] = res[0][1]
    res_dict["course_abbr"] = res[0][2]
    res_dict["semester"] = res[0][3]
    res_dict["course_code"] = course_code
    res_dict["paper_code"] = res[0][5]
    res_dict["scheme"] = res[0][6]
    res_dict["no_of_co"] = res[0][7]
    res_dict["no_of_pr"] = res[0][8]
    res_dict['exam_type'] = res[0][9]

    query = f'select program from programs where program_code = "{res_dict["program_code"]}"'
    cur.execute(query)
    res_dict["program"] = cur.fetchall()[0][0]

    query = f'select * from course_markings_{res_dict["program_code"]} where course_code = "{course_code}"'
    cur.execute(query)
    res = cur.fetchall()
    res_dict["ese_th"] = int(res[0][1])
    res_dict["ese_pr"] = int(res[0][2])
    res_dict["term_work"] = int(res[0][3])
    res_dict["class_test"] = int(res[0][4])
    res_dict["extra_test"] = int(res[0][5])
    res_dict["mcq_ass"] = int(res[0][6])
    res_dict["micro_project"] = int(res[0][7])

    course_type = {}

    if res_dict["ese_th"] != 0:
        course_type["ese_th"] = True
    else:
        course_type["ese_th"] = False

    if res_dict['ese_pr'] != 0:
        course_type["ese_pr"] = True
    else:
        course_type["ese_pr"] = False

    if res_dict['term_work'] != 0:
        course_type["term_work"] = True
    else:
        course_type["term_work"] = False

    if res_dict['class_test'] != 0:
        course_type["class_test"] = True
    else:
        course_type["class_test"] = False

    if res_dict['extra_test'] != 0:
        course_type["extra_test"] = True
    else:
        course_type["extra_test"] = False

    if res_dict['micro_project'] != 0:
        course_type["micro_project"] = True
    else:
        course_type["micro_project"] = False

    if res_dict['mcq_ass'] != 0:
        course_type["mcq_ass"] = True
    else:
        course_type["mcq_ass"] = False

    res_dict['course_type'] = course_type
    return res_dict
