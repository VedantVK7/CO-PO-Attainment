import openpyxl as op
import mysql.connector as mc
from tkinter import filedialog
from tkinter import messagebox
import logging as log


def class_test_1(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\class_test_1.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(14 + i)] = i + 1
        sheet['B' + str(14 + i)] = sorted_result[i][0]
        sheet['C' + str(14 + i)] = sorted_result[i][1]
        sheet['D' + str(14 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'class_test_1_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def online_class_test_1(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\online_class_test_1.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(11 + i)] = i + 1
        sheet['B' + str(11 + i)] = sorted_result[i][0]
        sheet['C' + str(11 + i)] = sorted_result[i][1]
        sheet['D' + str(11 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'online_class_test_1_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def online_class_test_2(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\online_class_test_2.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(11 + i)] = i + 1
        sheet['B' + str(11 + i)] = sorted_result[i][0]
        sheet['C' + str(11 + i)] = sorted_result[i][1]
        sheet['D' + str(11 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'online_class_test_2_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def online_extra_test(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\online_extra_test.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(11 + i)] = i + 1
        sheet['B' + str(11 + i)] = sorted_result[i][0]
        sheet['C' + str(11 + i)] = sorted_result[i][1]
        sheet['D' + str(11 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'online_extra_test_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def class_test_2(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\class_test_2.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(14 + i)] = i + 1
        sheet['B' + str(14 + i)] = sorted_result[i][0]
        sheet['C' + str(14 + i)] = sorted_result[i][1]
        sheet['D' + str(14 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'class_test_2_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def co_po_mapping(course_code,program_code):
    log.basicConfig(filename='logs.log',
                    filemode='a',
                    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    level=log.NOTSET)
    values = get_sub_details(course_code,program_code=program_code)

    file_path = 'Excel Templates\\copomapping.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = values["semester"]
    sheet['E4'] = values["course_name"]
    sheet['E5'] = values["course_code"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()
    try:
        cur.execute(f'select num_po,num_pso from programs where program_code = "{program_code}"')
    except Exception as e:
        messagebox.showwarning("Error", 'POs & PSOs not specified yet.')
        log.exception(e)
        return False

    res = cur.fetchall()
    num_po = res[0][0]
    num_pso = res[0][1]

    for i in range(num_po):
        cell = f'{chr(66 + i)}8'
        sheet[cell] = f"PO{i+1}"
        pass
    for i in range(num_pso):
        cell = f'{chr(66 + num_po + i)}8'
        sheet[cell] = f"PSO{i+1}"
        pass

    no_of_co = values['no_of_co']
    for i in range(no_of_co):
        cell = "A" + str(9 + i)
        sheet[cell] = "CO " + chr(97 + i)
        pass

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'co_po_mapping_{values["course_abbr"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def course_exit_survey(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)
    no_of_co = values['no_of_co']

    file_path = 'Excel Templates\\course_exit_survey.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(9 + i)] = i + 1
        sheet['B' + str(9 + i)] = sorted_result[i][0]
        sheet['C' + str(9 + i)] = sorted_result[i][1]
        sheet['D' + str(9 + i)] = sorted_result[i][2]

    for i in range(no_of_co):
        cell = chr(69 + i) + "8"
        sheet[cell] = "CO " + chr(97 + i)
        pass

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'course_exit_survey_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def extra_test(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\extra_test.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(14 + i)] = i + 1
        sheet['B' + str(14 + i)] = sorted_result[i][0]
        sheet['C' + str(14 + i)] = sorted_result[i][1]
        sheet['D' + str(14 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'extra_test_marks_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def marks_entry(course_code, staff_uname, info_dict):
    th_col = pr_col = term_work_col = micro_project_col = mcq_ass_col = False
    col_arr = []

    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\marks_entry.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]

    if values["ese_th"] != 0:
        th_col = True
        col_arr.append(1)
    else:
        col_arr.append(0)

    if values['ese_pr'] != 0:
        pr_col = True
        col_arr.append(1)
    else:
        col_arr.append(0)

    if values['term_work'] != 0:
        term_work_col = True
        col_arr.append(1)
    else:
        col_arr.append(0)

    if values['micro_project'] != 0:
        micro_project_col = True
        col_arr.append(1)
    else:
        col_arr.append(0)

    if values['mcq_ass'] != 0:
        mcq_ass_col = True
        col_arr.append(1)
    else:
        col_arr.append(0)

    head = 68
    if th_col:
        cell = chr(head + col_arr[0])
        sheet[cell + "8"] = values['ese_th']
        sheet[cell + "9"] = 'ESE-Th'

    if pr_col:
        cell = chr(head + sum(col_arr[:2]))
        sheet[cell + "8"] = values['ese_pr']
        sheet[cell + "9"] = 'ESE-Pr'

    if term_work_col:
        cell = chr(head + sum(col_arr[:3]))
        sheet[cell + "8"] = values['term_work']
        sheet[cell + "9"] = 'Term-Work'

    if micro_project_col:
        cell = chr(head + sum(col_arr[:4]))
        sheet[cell + "8"] = values['micro_project']
        sheet[cell + "9"] = 'Micro Project'

    if mcq_ass_col:
        for i in range(values['no_of_co']):
            cell = chr(head + sum(col_arr[:5]) + i)
            sheet[cell + "8"] = values['mcq_ass']
            sheet[cell + "9"] = f'MCQ CO {chr(97 + i)}'
        pass

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(10 + i)] = i + 1
        sheet['B' + str(10 + i)] = sorted_result[i][0]
        sheet['C' + str(10 + i)] = sorted_result[i][1]
        sheet['D' + str(10 + i)] = sorted_result[i][2]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'marks_entry_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
    return True


def students_entry(course_code, staff_uname, info_dict):
    values = get_sub_details(course_code, staff_uname)

    file_path = 'Excel Templates\\students.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['D2'] = values["program"]
    sheet['D3'] = info_dict["academic_year"]
    sheet['D4'] = values["semester"]
    sheet['D5'] = values["course_name"]
    sheet['D6'] = values["course_code"]
    sheet['D7'] = values["staff_name"]

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'students_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)

    print('done')
    return True


def term_work(course_code, staff_uname, info_dict):
    th_col = pr_col = term_work_col = micro_project_col = mcq_ass_col = False
    col_arr = []

    values = get_sub_details(course_code, staff_uname)
    no_of_co = values['no_of_co']

    file_path = 'Excel Templates\\term_work_marks.xlsx'

    workbook = op.load_workbook(file_path)
    sheet = workbook.active

    sheet['E2'] = values["program"]
    sheet['E3'] = info_dict["academic_year"]
    sheet['E4'] = values["semester"]
    sheet['E5'] = values["course_name"]
    sheet['E6'] = values["course_code"]
    sheet['E7'] = values["staff_name"]
    sheet['E8'] = values["no_of_pr"]
    sheet['E10'] = values["term_work"]

    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    query = f'select * from co_wise_experiments_{values["course_abbr"]}'
    cur.execute(query)
    result = cur.fetchall()
    for i in range(no_of_co):
        cell = chr(70 + i) + "9"
        sheet[cell] = result[0][1 + i]
        cell2 = chr(70 + i) + "10"
        sheet[cell2] = f'=IFERROR({cell}/$E$8,"-")'
        cell = chr(70 + i) + "11"
        sheet[cell] = "CO " + chr(97 + i)
        pass

    query = f'select roll_no,enrollment_no,student_name from `students_{values["course_abbr"]}_{info_dict["academic_year"]}_{info_dict["examination"]}_{info_dict["scheme"]}`'
    cur.execute(query)
    result = cur.fetchall()

    sorted_result = sorted(result, key=lambda x: x[0])
    for i in range(len(result)):
        sheet['A' + str(12 + i)] = i + 1
        sheet['B' + str(12 + i)] = sorted_result[i][0]
        sheet['C' + str(12 + i)] = sorted_result[i][1]
        sheet['D' + str(12 + i)] = sorted_result[i][2]
        for j in range(no_of_co):
            cell = chr(70 + j) + str(12 + i)
            cell2 = chr(70 + j) + "10"
            sheet[cell] = f'=E{12 + i} * {cell2}'

    new_path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=f'term_work_marks_{values["course_abbr"]}_{info_dict["academic_year"]} template',
                                            filetypes=[("Excel FIle", '.xlsx')])
    if new_path == '':
        return False
    workbook.save(new_path)
    print('done')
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
