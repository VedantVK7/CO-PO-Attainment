-- CO-PO Attainment database schema reference
--
-- templates. Dynamic identifiers use placeholder text because the app builds
-- many table names from runtime input.

CREATE TABLE IF NOT EXISTS `admins` (
    `username` varchar(50) NOT NULL,
    `password` varchar(255) NOT NULL,
    `program_code` varchar(10) NOT NULL,
    PRIMARY KEY (`username`)
);

CREATE TABLE IF NOT EXISTS `programs` (
    `program_code` varchar(10) NOT NULL,
    `program` varchar(100) NOT NULL,
    `num_po` int(11) DEFAULT NULL,
    `num_pso` int(11) DEFAULT NULL,
    PRIMARY KEY (`program_code`)
);

CREATE TABLE IF NOT EXISTS `all_staffs` (
    `staff_username` varchar(50) NOT NULL,
    `staff_password` varchar(50) DEFAULT NULL,
    `staff_name` varchar(100) DEFAULT NULL,
    `program_code` varchar(10) DEFAULT NULL,
    PRIMARY KEY (`staff_username`)
);

CREATE TABLE IF NOT EXISTS `academic_years` (
    `academic_year` varchar(10) NOT NULL,
    `scheme` varchar(1) NOT NULL,
    PRIMARY KEY (`academic_year`, `scheme`)
);

CREATE TABLE IF NOT EXISTS `schemes` (
    `scheme` varchar(1) NOT NULL,
    PRIMARY KEY (`scheme`)
);

CREATE TABLE IF NOT EXISTS `staffs_<program_code>` (
    `staff_username` varchar(50) NOT NULL,
    `staff_password` varchar(50) DEFAULT NULL,
    `staff_name` varchar(100) DEFAULT NULL,
    PRIMARY KEY (`staff_username`),
    UNIQUE KEY `staff_password` (`staff_password`)
);

CREATE TABLE IF NOT EXISTS `course_details_<program_code>` (
    `course_code` varchar(10) NOT NULL,
    `course_name` varchar(100) NOT NULL,
    `course_abbr` varchar(10) NOT NULL,
    `semester` int(11) NOT NULL,
    `program_code` varchar(10) DEFAULT NULL,
    `paper_code` int(11) NOT NULL,
    `scheme` varchar(1) DEFAULT NULL,
    `no_of_co` int(11) NOT NULL,
    `no_of_practical` int(11) NOT NULL,
    `exam_type` varchar(15) DEFAULT NULL,
    PRIMARY KEY (`course_code`)
);

CREATE TABLE IF NOT EXISTS `course_markings_<program_code>` (
    `course_code` varchar(10) NOT NULL,
    `ese_th_marks` int(11) NOT NULL,
    `ese_pr_marks` int(11) NOT NULL,
    `term_work_marks` int(11) NOT NULL,
    `class_test_marks` int(11) NOT NULL,
    `extra_test_marks` int(11) NOT NULL,
    `MCQ_Ass_marks` int(11) NOT NULL,
    `micro_project_marks` int(11) NOT NULL,
    PRIMARY KEY (`course_code`)
);

CREATE TABLE IF NOT EXISTS `course_outcomes_<course_abbr>` (
    `course_code` varchar(10) DEFAULT NULL,
    `course_outcome` varchar(10) NOT NULL,
    `outcome_title` varchar(200) DEFAULT NULL,
    PRIMARY KEY (`course_outcome`)
);

CREATE TABLE IF NOT EXISTS `co_wise_experiments_<course_abbr>` (
    `course_code` varchar(10) DEFAULT NULL,
    `CO_1` int(11) NOT NULL,
    `CO_2` int(11) NOT NULL,
    `CO_3` int(11) NOT NULL,
    `CO_4` int(11) NOT NULL,
    `CO_5` int(11) NOT NULL,
    `CO_6` int(11) NOT NULL,
    `CO_7` int(11) NOT NULL,
    `CO_8` int(11) NOT NULL,
    `CO_9` int(11) NOT NULL,
    `CO_10` int(11) NOT NULL,
    PRIMARY KEY (`course_code`)
);

CREATE TABLE IF NOT EXISTS `co_po_mapping_<course_abbr>` (
    `CO` varchar(5) NOT NULL,
    `PO1` float(5) DEFAULT NULL,
    `PO2` float(5) DEFAULT NULL,
    `PO3` float(5) DEFAULT NULL,
    `PO4` float(5) DEFAULT NULL,
    `PO5` float(5) DEFAULT NULL,
    `PO6` float(5) DEFAULT NULL,
    `PO7` float(5) DEFAULT NULL,
    `PO8` float(5) DEFAULT NULL,
    `PO9` float(5) DEFAULT NULL,
    `PO10` float(5) DEFAULT NULL,
    `PSO1` float(5) DEFAULT NULL,
    `PSO2` float(5) DEFAULT NULL,
    `PSO3` float(5) DEFAULT NULL,
    `PSO4` float(5) DEFAULT NULL,
    `PSO5` float(5) DEFAULT NULL,
    `PSO6` float(5) DEFAULT NULL,
    `PSO7` float(5) DEFAULT NULL,
    `PSO8` float(5) DEFAULT NULL,
    `PSO9` float(5) DEFAULT NULL,
    `PSO10` float(5) DEFAULT NULL,
    PRIMARY KEY (`CO`)
);

CREATE TABLE IF NOT EXISTS `co_po_average_<course_abbr>` (
    `course_code` varchar(5) NOT NULL,
    `PO1` float(5) DEFAULT NULL,
    `PO2` float(5) DEFAULT NULL,
    `PO3` float(5) DEFAULT NULL,
    `PO4` float(5) DEFAULT NULL,
    `PO5` float(5) DEFAULT NULL,
    `PO6` float(5) DEFAULT NULL,
    `PO7` float(5) DEFAULT NULL,
    `PO8` float(5) DEFAULT NULL,
    `PO9` float(5) DEFAULT NULL,
    `PO10` float(5) DEFAULT NULL,
    `PSO1` float(5) DEFAULT NULL,
    `PSO2` float(5) DEFAULT NULL,
    `PSO3` float(5) DEFAULT NULL,
    `PSO4` float(5) DEFAULT NULL,
    `PSO5` float(5) DEFAULT NULL,
    `PSO6` float(5) DEFAULT NULL,
    `PSO7` float(5) DEFAULT NULL,
    `PSO8` float(5) DEFAULT NULL,
    `PSO9` float(5) DEFAULT NULL,
    `PSO10` float(5) DEFAULT NULL,
    PRIMARY KEY (`course_code`)
);

CREATE TABLE IF NOT EXISTS `program_outcomes_<program_code>` (
    `program_code` varchar(10) DEFAULT NULL,
    `program_outcome` varchar(10) NOT NULL,
    `outcome_title` varchar(200) DEFAULT NULL,
    PRIMARY KEY (`program_outcome`)
);

CREATE TABLE IF NOT EXISTS `program_specific_outcomes_<program_code>` (
    `program_code` varchar(10) DEFAULT NULL,
    `program_specific_outcome` varchar(10) NOT NULL,
    `outcome_title` varchar(200) DEFAULT NULL,
    PRIMARY KEY (`program_specific_outcome`)
);

CREATE TABLE IF NOT EXISTS `assigned_staffs_<program_code>` (
    `staff_name` varchar(100) DEFAULT NULL,
    `course_abbr` varchar(10) DEFAULT NULL,
    `course_name` varchar(100) DEFAULT NULL,
    `academic_year` varchar(10) DEFAULT NULL,
    `scheme` varchar(1) DEFAULT NULL,
    `examination` varchar(10) DEFAULT NULL,
    CONSTRAINT `unique_keys` UNIQUE (`staff_name`, `course_abbr`, `course_name`, `academic_year`, `scheme`, `examination`)
);

CREATE TABLE IF NOT EXISTS `students_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `roll_no` int(11) DEFAULT NULL,
    `student_name` varchar(100) DEFAULT NULL,
    `scheme` varchar(1) DEFAULT NULL,
    `semester` int(11) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`),
    UNIQUE KEY `roll_no` (`roll_no`)
);

CREATE TABLE IF NOT EXISTS `threshold_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `ese_th` float(10) DEFAULT NULL,
    `ese_pr` float(10) DEFAULT NULL,
    `term_work` float(10) DEFAULT NULL,
    `class_test` float(10) DEFAULT NULL,
    `extra_test` float(10) DEFAULT NULL,
    `micro_project` float(10) DEFAULT NULL,
    `mcq_ass` float(10) DEFAULT NULL
);

CREATE TABLE IF NOT EXISTS `stud_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `ese_th` int(10) DEFAULT NULL,
    `ese_pr` int(10) DEFAULT NULL,
    `term_work` int(10) DEFAULT NULL,
    `micro_project` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_mcq_ass_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `CO_1` int(10) DEFAULT NULL,
    `CO_2` int(10) DEFAULT NULL,
    `CO_3` int(10) DEFAULT NULL,
    `CO_4` int(10) DEFAULT NULL,
    `CO_5` int(10) DEFAULT NULL,
    `CO_6` int(10) DEFAULT NULL,
    `CO_7` int(10) DEFAULT NULL,
    `CO_8` int(10) DEFAULT NULL,
    `CO_9` int(10) DEFAULT NULL,
    `CO_10` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_term_work_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `CO_1` int(10) DEFAULT NULL,
    `CO_2` int(10) DEFAULT NULL,
    `CO_3` int(10) DEFAULT NULL,
    `CO_4` int(10) DEFAULT NULL,
    `CO_5` int(10) DEFAULT NULL,
    `CO_6` int(10) DEFAULT NULL,
    `CO_7` int(10) DEFAULT NULL,
    `CO_8` int(10) DEFAULT NULL,
    `CO_9` int(10) DEFAULT NULL,
    `CO_10` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `num_question_ct1_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `question` varchar(10) NOT NULL,
    `Count` int(5) DEFAULT NULL,
    PRIMARY KEY (`question`)
);

CREATE TABLE IF NOT EXISTS `stud_ct1_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `Q1_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    `Q2_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `num_question_ct2_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `question` varchar(10) NOT NULL,
    `Count` int(5) DEFAULT NULL,
    PRIMARY KEY (`question`)
);

CREATE TABLE IF NOT EXISTS `stud_ct2_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `Q1_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    `Q2_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `num_question_extra_test_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `question` varchar(10) NOT NULL,
    `Count` int(5) DEFAULT NULL,
    PRIMARY KEY (`question`)
);

CREATE TABLE IF NOT EXISTS `stud_extra_test_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `Q1_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    `Q2_<question_no>_CO_<mapped_co>` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_online_ct1_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `total_marks` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_online_ct1_co_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `CO` varchar(5) NOT NULL,
    PRIMARY KEY (`CO`)
);

CREATE TABLE IF NOT EXISTS `stud_online_ct2_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `total_marks` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_online_ct2_co_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `CO` varchar(5) NOT NULL,
    PRIMARY KEY (`CO`)
);

CREATE TABLE IF NOT EXISTS `stud_online_extra_test_marks_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `enrollment_no` bigint(15) NOT NULL,
    `total_marks` int(10) DEFAULT NULL,
    PRIMARY KEY (`enrollment_no`)
);

CREATE TABLE IF NOT EXISTS `stud_online_extra_test_co_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `CO` varchar(5) NOT NULL,
    PRIMARY KEY (`CO`)
);

CREATE TABLE IF NOT EXISTS `stud_course_exit_result_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `Grade` int(20) NOT NULL,
    `CO_a` int(5) DEFAULT NULL,
    `CO_b` int(5) DEFAULT NULL,
    `CO_c` int(5) DEFAULT NULL,
    `CO_d` int(5) DEFAULT NULL,
    `CO_e` int(5) DEFAULT NULL,
    `CO_f` int(5) DEFAULT NULL,
    `CO_g` int(5) DEFAULT NULL,
    `CO_h` int(5) DEFAULT NULL,
    `CO_i` int(5) DEFAULT NULL,
    `CO_j` int(5) DEFAULT NULL,
    PRIMARY KEY (`Grade`)
);

CREATE TABLE IF NOT EXISTS `attainment_<category>_<course_abbr>_<academic_year>_<examination>_<scheme>` (
    `CO_a` float(10) DEFAULT NULL,
    `CO_b` float(10) DEFAULT NULL,
    `CO_c` float(10) DEFAULT NULL,
    `CO_d` float(10) DEFAULT NULL,
    `CO_e` float(10) DEFAULT NULL,
    `CO_f` float(10) DEFAULT NULL,
    `CO_g` float(10) DEFAULT NULL,
    `CO_h` float(10) DEFAULT NULL,
    `CO_i` float(10) DEFAULT NULL,
    `CO_j` float(10) DEFAULT NULL
);

-- Notes on dynamic families:
-- 1. `co_wise_experiments_<course_abbr>`, `co_po_mapping_<course_abbr>`,
--    `co_po_average_<course_abbr>`, `stud_mcq_ass_marks_<...>`,
--    `stud_term_work_marks_<...>`, and the attainment tables grow with the
--    number of CO/PO/PSO items configured at runtime.
-- 2. The `stud_ct1_marks_<...>`, `stud_ct2_marks_<...>`, and
--    `stud_extra_test_marks_<...>` columns are generated from the uploaded
--    question-to-CO mapping, so the exact column names depend on the file.
-- 3. The template above uses representative column names to document the
--    structure the application builds at runtime.
