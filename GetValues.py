import mysql.connector as mc


def get_sub_details(course_code, staff_uname=None, program_code=None):
    res_dict = {}
    conn = mc.connect(host="localhost", user="root", password="manager", database="sesp")
    cur = conn.cursor()

    if staff_uname is not None:
        query = f'select staff_name,program_code from all_staffs where staff_username = "{staff_uname}"'
        cur.execute(query)
        res = cur.fetchall()
        res_dict["staff_name"] = res[0][0]
        res_dict["program_code"] = res[0][1]
    elif program_code is not None:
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
