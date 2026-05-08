import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="student_db"
)

cursor=conn.cursor()

#cursor.execute("CREATE TABLE students(id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(100),age INT,email VARCHAR(200))")
# cursor.execute("INSERT into students(name,age,email)VALUES(%s,%s,%s)",("Divya",26,"tripathidivya9876@gmail.com"))
# conn.commit()
# print("Inserted values")
# cursor.execute("SELECT * FROM students")
# for row in cursor.fetchall():
#     print(row)
# cursor.execute("INSERT into students(name,age,email)VALUES(%s,%s,%s)",("Ankita",22,"Ankita@gmail.com"))
# conn.commit()
# cursor.execute("ALTER TABLE students ADD course VARCHAR(15)")
# conn.commit()
# query = "UPDATE students SET course=%s WHERE id=%s" 
# values = ("B.TECH", 2)

# cursor.execute(query, values)
# conn.commit()
#cursor.execute("CREATE TABLE courses(id INT AUTO_INCREMENT PRIMARY KEY, course_name VARCHAR(200),course_id VARCHAR(200))")
#cursor.execute("ALTER TABLE students ADD phone_no VARCHAR(15),ADD DOB VARCHAR(20), ADD gender VARCHAR(15), ADD address VARCHAR(100),ADD admission_date VARCHAR(20)") 
#conn.commit()
# data = [
# ("Amit Sharma", 20, "amit.sharma@gmail.com", "9876543210", "Male", "2023-07-10", "Lucknow"),
# ("Priya Singh", 21, "priya.singh@gmail.com", "9123456780", "Female", "2023-07-12", "Kanpur"),
# ("Rahul Verma", 22, "rahul.verma@gmail.com", "9988776655", "Male", "2023-07-15", "Delhi"),
# ("Neha Gupta", 19, "neha.gupta@gmail.com", "9871234567", "Female", "2023-07-18", "Noida"),
# ("Arjun Yadav", 23, "arjun.yadav@gmail.com", "9012345678", "Male", "2023-07-20", "Varanasi"),
# ("Sneha Kapoor", 20, "sneha.kapoor@gmail.com", "9090909090", "Female", "2023-07-22", "Mumbai"),
# ("Vikas Mishra", 24, "vikas.mishra@gmail.com", "8887776665", "Male", "2023-07-25", "Allahabad"),
# ("Pooja Mehta", 21, "pooja.mehta@gmail.com", "9776655443", "Female", "2023-07-28", "Jaipur"),
# ("Rohit Kumar", 22, "rohit.kumar@gmail.com", "9665544332", "Male", "2023-07-30", "Patna"),
# ("Anjali Das", 20, "anjali.das@gmail.com", "9554433221", "Female", "2023-08-01", "Kolkata")
# ]

# query = "INSERT INTO students (name, age, email, phone_no, gender, admission_date, address) VALUES (%s, %s, %s, %s, %s, %s, %s)"

# cursor.executemany(query, data)
# conn.commit()
# query="UPDATE students SET dob=%s where id=%s"
# data=[("2003-05-12",1),("2002-08-25",2),("2001-03-18",3),("2004-11-09",4),("2000-01-30",5),("2003-06-14",6),("1999-09-05",7),("2002-12-20",8),("2001-07-07",9),("2003-02-11",10)]
# cursor.executemany(query,data)
# conn.commit()
# cursor.execute("SET @count = 0")

# cursor.execute("""
# UPDATE students
# SET id = (@count := @count + 1)
# ORDER BY id
# """)

# conn.commit()
# cursor.execute("UPDATE students SET dob = NULL")
# conn.commit()
# cursor.execute("CREATE TABLE teachers(id INT auto_increment primary key,name VARCHAR(50), email VARCHAR(60), phone_no VARCHAR(50),department_id VARCHAR(50))")
# conn.commit()
# print("table created")
# data = [
# (1, 'Dr. Rajesh Sharma', 'rajesh.sharma@gmail.com', '9876501234', 101),
# (2, 'Anita Verma', 'anita.verma@gmail.com', '9123405678', 102),
# (3, 'Suresh Kumar', 'suresh.kumar@gmail.com', '9988771122', 103),
# (4, 'Neha Singh', 'neha.singh@gmail.com', '9871230098', 101),
# (5, 'Vikas Gupta', 'vikas.gupta@gmail.com', '9012300456', 104),
# (6, 'Pooja Mishra', 'pooja.mishra@gmail.com', '9090807060', 102),
# (7, 'Amit Tiwari', 'amit.tiwari@gmail.com', '8887700112', 103),
# (8, 'Sneha Kapoor', 'sneha.kapoor@gmail.com', '9776655001', 104),
# (9, 'Rohit Yadav', 'rohit.yadav@gmail.com', '9665544002', 101),
# (10, 'Kavita Joshi', 'kavita.joshi@gmail.com', '9554433003', 102)
# ]

# query = """
# INSERT INTO teachers (id, name, email, phone_no, department_id)
# VALUES (%s, %s, %s, %s, %s)
# """

# cursor.executemany(query, data)
# conn.commit()

# print("Teachers inserted successfully")
#cursor.execute("CREATE TABLE department (id int auto_increment primary key, dep_name VARCHAR(100))")
# data = [
# (101, 'Computer Science'),
# (102, 'Information Technology'),
# (103, 'Mechanical Engineering'),
# (104, 'Electrical Engineering'),
# (105, 'Civil Engineering'),
# (106, 'Mathematics'),
# (107, 'Physics'),
# (108, 'Chemistry'),
# (109, 'Commerce'),
# (110, 'Management')
# ]

# query = "INSERT INTO department (id, dep_name) VALUES (%s, %s)"

# cursor.executemany(query, data)
# conn.commit()

# print("Departments inserted successfully")
# cursor.execute("ALTER TABLE courses ADD duration VARCHAR(50)")
# conn.commit()
# print ("done")
# cursor.execute("INSERT into courses(course_name,department_id,duration)VALUES(%s,%s)")
# data=[]
# cursor.execute("UPDATE teachers SET department_id=NULL")
# conn.commit()
# query="UPDATE teachers SET department_id=%s where id=%s"
# data=[("101",1),("102",2),("103",3),("104",4),("105",5),("106",6),("107",7),("108",8),("109",9),("110",10)]
# cursor.executemany(query,data)
# conn.commit()
# query=("INSERT INTO courses (course_name, department_id, duration) VALUES (%s,%s,%s)")
# data=[('Machine Design', 103, 260),
# ('Electrical Circuits', 104, 220),
# ('Digital Electronics', 104, 210),
# ('Structural Engineering', 105, 270),
# ('Construction Management', 105, 230),
# ('Linear Algebra', 106, 200),
# ('Calculus', 106, 220),
# ('Quantum Physics', 107, 240),
# ('Classical Mechanics', 107, 230),
# ('Organic Chemistry', 108, 210),
# ('Physical Chemistry', 108, 220),
# ('Accounting', 109, 180),
# ('Business Law', 109, 170),
# ('Human Resource Management', 110, 180),
# ('Marketing Management', 110, 190)]
# cursor.executemany(query,data)
# conn.commit()
# query="UPDATE courses SET id=%s where id=%s"
# data=[("1012",1022),("1013",1034),("1021",1045),("1022",1055),("1031",1066),("1032",1077),("1041",1088),("1042",1099),("1051",1100),("1052",1111),("1061",1112),("1062",1113),("1071",1114),("1072",1115),("1081",1116),("1082",1117),("1091",1118),("1092",1119),("1101",1120),("1102",1121)]
# cursor.executemany(query,data)
# conn.commit()
# cursor.execute("CREATE TABLE subjects(id int auto_increment primary key,name VARCHAR(100),course_id VARCHAR(50),semester int) ")
# query="INSERT INTO subjects (id, name, course_id, semester) VALUES (%s,%s,%s,%s)"
# data=[(1, 'Programming in C', 1011, 1),
# (2, 'Mathematics I', 1062, 1),
# (3, 'Data Structures ', 1012, 3),
# (4, 'Algorithms', 1012, 3),
# (5, 'Operating Systems Concepts', 1013, 5),
# (6, 'System Programming', 1011, 5),
# (7, 'Computer Networks', 1021, 4),
# (8, 'Web Technologies', 1022, 2),
# (9, 'Engineering Mechanics', 1072, 3),
# (10, 'Thermodynamics II', 1031, 3),
# (11, 'Machine Design I', 1032, 6),
# (12, 'Hydrocarbons', 1081, 6),
# (13, 'Circuit Theory', 1041, 2),
# (14, 'Matrices and Determinants', 1061, 2),
# (15, 'Digital Logic Design', 1042, 3),
# (16, 'Angular Momentum', 1071, 3),
# (17, 'Structural Analysis', 1051, 5),
# (18, 'Construction material', 1052, 5),
# (19, 'Construction Planning', 1052, 6),
# (20, 'Chemical kinetics', 1082, 6),
# (21,'Taxation',1091,4),
# (22,'Contract Law',1092,2),
# (23,'Principle of HRM',1101,2),
# (24,'Digital Marketing',1102,4)]
# cursor.executemany(query,data)
# conn.commit()
# cursor.execute("ALTER TABLE students ADD course_id VARCHAR(50)")
# conn.commit()
# query="UPDATE students SET course_id=%s where id=%s"
# data=[("1011",1),("1021",2),("1032",3),("1041",4),("1052",5),("1061",6),("1072",7),("1081",8),("1092",9),("1101",10)]
# cursor.executemany(query,data)
# conn.commit()
# cursor.execute("CREATE TABLE teacher_subjects(id int auto_increment primary key,teacher_id int,subject_id int)")
# conn.commit()
# query="UPDATE subjects SET id=%s where id=%s"
# data=[("C1011",1),("M1062",2),("DS1012",3),("AL1012",4),("OS1013",5),("SP1011",6),("CN1021",7),("WT1022",8),("EM1072",9),("TH1031",10),("MD1032",11),("HY1081",12),("CT1041",13),("MD1061",14),("DLD1042",15),("AM1071",16),("SA1051",17),("CM1052",18),("CP1052",19),("CK1082",20),("TX1091",21),("CL1092",22),("PH1101",23),("DM1102",24)]
# cursor.executemany(query,data)
# conn.commit()
# query="ALTER TABLE subjects MODIFY COLUMN id VARCHAR(10)"
# cursor.execute(query)
# print("done")
# data=[(1,"1","AL1012"),(2,"2","WT1022"),(3,"3","MD1032"),(4,"4","CT1041"),(5,"5","SA1051"),(6,"6","MD1061"),(7,"7","AM1071"),(8,"8","CK1082"),(9,"9","CL1092"),(10,"10","DM1102")]

# cursor.executemany("INSERT into teacher_subjects(id,teacher_id,subject_id) VALUES (%s,%s,%s)",data)

# conn.commit()
# cursor.execute("ALTER TABLE teacher_subjects MODIFY COLUMN subject_id VARCHAR(50)")
# conn.commit()
# query="UPDATE teacher_subjects SET subject_id=%s where id=%s"
# data=[("AL1012",1),("WT1022",2),("MD1032",3),("CT1041",4),("SA1051",5),("MD1061",6),("AM1071",7),("CK1082",8),("CL1092",9),("DM1102",10)]
# cursor.executemany(query,data)
# conn.commit()
# query="ALTER TABLE teacher ADD CONSTRAINT FK_Departmentteacher FOREIGN KEY(department_id) "
# query="ALTER TABLE teachers DROP COLUMN department_id"
# cursor.execute(query)
# conn.commit()

# query=" ALTER TABLE teachers ADD  COLUMN department_id int"
# cursor.execute(query)
# conn.commit()
# query="ALTER TABLE teachers ADD CONSTRAINT fk_department FOREIGN KEY (department_id) REFERENCES department(id)"

# cursor.execute(query)
# conn.commit()
# cursor.execute("ALTER TABLE department DROP column id")
# conn.commit()
# query = """
# ALTER TABLE department
# MODIFY id INT NOT NULL AUTO_INCREMENT
# """
# cursor.execute(query)
# conn.commit()
# cursor.execute("SELECT * FROM department ORDER BY id ASC")
# rows = cursor.fetchall()

# for row in rows:
#     print(row)
# query = """
# ALTER TABLE teachers
# ADD CONSTRAINT fk_teachers_department
# FOREIGN KEY (department_id)
# REFERENCES department(id)
# """
# cursor.execute(query)
# conn.commit()
# query="ALTER TABLE courses add constraint fk_dep FOREIGN KEY (department_id) REFERENCES department(id)"
# cursor.execute(query)
# conn.commit()


# query=("INSERT INTO courses (course_name, duration, department_id) VALUES (%s,%s,%s)")
# data=('DAA',  260, 103)
# cursor.execute(query,data)
# conn.commit()
# query="ALTER TABLE teachers ADD CONSTRAINT fk_depo FOREIGN KEY (department_id) REFERENCES department(id)"
# cursor.execute(query)
# query="UPDATE teachers SET department_id=%s where id=%s"
# values=(("101",1),("102",2),("103",3),("104",4),("105",5),("106",6),("107",7),("108",8),("109",9),("110",10))
# cursor.executemany(query,values)
# conn.commit()
# query="ALTER TABLE courses ADD CONSTRAINT fk_depp FOREIGN KEY(department_id) REFERENCES department(id)"
# cursor.execute(query)
# query="INSERT into courses(course_name,duration,department_id) VALUES (%s,%s,%s)"
# data=[('B.Tech Computer Science', '4 Years', 101),('B.Tech Information Technology', '4 Years', 102),('B.Tech Mechanical Engineering', '4 Years', 103),('B.Tech Civil Engineering', '4 Years', 104),('B.Tech Electrical Engineering', '4 Years', 105),('B.Sc Mathematics', '3 Years', 106),('B.Sc Physics', '3 Years', 107),('M.Sc Chemistry', '2 Years', 108),('BBA', '3 Years', 109),('MBA', '2 Years', 110)]
# cursor.executemany(query,data)
# conn.commit()
# print("done")
# query="ALTER TABLE students ADD CONSTRAINT fk_course FOREIGN KEY(course_id) REFERENCES courses(id)"
# cursor.execute(query)
# query="UPDATE students SET course_id=%s where id=%s"
# values=[("1142",1),("1143",2),("1144",3),("1145",4),("1146",5),("1147",6),("1148",7),("1149",8),("1150",9),("1151",10)]
# cursor.executemany(query,values)
# conn.commit()
# query="ALTER TABLE subjects ADD CONSTRAINT fk_subjects FOREIGN KEY(course_id) REFERENCES courses(id)"
# cursor.execute(query)
# print("done")
# query="ALTER TABLE subjects ADD CONSTRAINT fk_subject FOREIGN KEY(course_id) REFERENCES courses(id)"
# cursor.execute(query)
# query="ALTER TABLE subjects MODIFY id INT,MODIFY course_id INT"
# cursor.execute(query)
# query="INSERT into subjects(name,course_id,semester) VALUES (%s,%s,%s)"
# values=[("C Pogramming",1142,2),("Computer Networks",1143,6),("Engineering Mechanics",1144,2),("Circuit theory",1145,4),("Construction Management",1146,3),("Calculus",1147,6),("Thermodynamics",1148,6),("Organic chemistry",1149,2),("E-commerce",1150,4),("Human Resource Management",1151,5)]
# cursor.executemany(query,values)
# conn.commit()
# print("done")
# query="ALTER TABLE subjects MODIFY id INT NOT NULL AUTO_INCREMENT"
# cursor.execute(query)
# query="ALTER TABLE teacher_subjects ADD CONSTRAINT fk_sub FOREIGN KEY(subject_id) REFERENCES subjects(id)"
# cursor.execute(query)
# query="ALTER TABLE teacher_subjects MODIFY subject_id INT"
# cursor.execute(query)
# query="INSERT into teacher_subjects(teacher_id,subject_id) VALUES (%s,%s)"
# values=[(1,21),(2,22),(3,23),(4,24),(5,25),(6,26),(7,27),(8,28),(9,29),(10,30)]
# cursor.executemany(query,values)
# conn.commit()
# query="CREATE TABLE enrollment (id INT AUTO_INCREMENT primary key, student_id INT, subject_id INT, semester INT, year INT)"
# cursor.execute(query)
# query="INSERT into enrollment(student_id, subject_id,semester, year) VALUES (%s,%s,%s,%s)"
# data=[(1,21,2,2023),(2,22,6,2023),(3,23,2,2023),(4,24,4,2023),(5,25,3,2023),(6,26,6,2023),(7,27,6,2023),(8,28,2,2023),(9,29,4,2023),(10,30,5,2023)]
# cursor.executemany(query,data)
# conn.commit()
#query="CREATE TABLE attendance(id INT AUTO_INCREMENT PRIMARY KEY, student_id INT, subject_id INT,date DATE, status VARCHAR(10))"
# query="ALTER TABLE enrollment ADD CONSTRAINT fk_enrollment FOREIGN KEY(student_id) REFERENCES students(id)"
#cursor.execute(query)
#conn.commit()
# query="ALTER TABLE attendance ADD CONSTRAINT fk_attend FOREIGN KEY(subject_id) REFERENCES subjects(id)"
# cursor.execute(query)
# query="INSERT INTO attendance(student_id,subject_id,date,status)VALUES(%s,%s,%s,%s)"
# values=[(1,21,"2023-8-10","PRESENT"),(2,22,"2023-8-10","ABSENT"),(3,23,"2023-8-10","PRESENT"),(4,24,"2023-8-10","ABSENT"),(5,25,"2023-8-10","PRESENT"),(6,26,"2023-8-10","ABSENT"),(7,27,"2023-8-10","PRESENT"),(8,28,"2023-8-10","ABSENT"),(9,29,"2023-8-10","PRESENT"),(10,30,"2023-8-10","ABSENT")]
# cursor.executemany(query,values)
# conn.commit()
# query="CREATE TABLE exams(id INT AUTO_INCREMENT PRIMARY KEY,subject_id INT,exam_type VARCHAR(10),date DATE )"
# cursor.execute(query)
# query="ALTER TABLE exams ADD CONSTRAINT fk_exam_subject FOREIGN KEY(subject_id) REFERENCES subjects(id)"
# cursor.execute(query)
# conn.commit()
# query="INSERT into exams(subject_id,exam_type,date) VALUES(%s,%s,%s)"
# values=[(21,"mid","2023-9-12"),(22,"final","2023-12-12"),(23,"mid","2023-9-12"),(24,"final","2023-12-12"),(25,"mid","2023-9-12"),(26,"final","2023-12-12"),(27,"mid","2023-9-28"),(28,"final","2023-12-12"),(29,"mid","2023-9-12"),(30,"final","2023-12-12")]
# cursor.executemany(query,values)
# conn.commit()
# query="CREATE TABLE results(id INT AUTO_INCREMENT PRIMARY KEY,student_id INT, exam_id INT, marks INT, grade VARCHAR(10))"
# cursor.execute(query)
# query="ALTER TABLE results ADD CONSTRAINT fk_result_exam FOREIGN KEY(exam_id) REFERENCES exams(id)"
# cursor.execute(query)
# query="INSERT into results(student_id,exam_id,marks,grade) VALUES(%s,%s,%s,%s)"
# values=[(1,11,98,"A"),(2,12,75,"B"),(3,13,62,"C"),(4,14,56,"D"),(5,15,86,"A"),(6,16,63,"C"),(7,17,69,"C"),(8,18,56,"D"),(9,19,90,"A"),(10,20,78,"B")]
# cursor.executemany(query,values)
# conn.commit()
# query="CREATE TABLE fees(id INT AUTO_INCREMENT PRIMARY KEY,student_id int,amount FLOAT,due_date DATE,status VARCHAR(20))"
# cursor.execute(query)
# query="ALTER TABLE fees ADD CONSTRAINT fk_student_fees FOREIGN KEY(student_id) REFERENCES students(id)"
# cursor.execute(query)
query="INSERT INTO fees(student_id, amount, due_date, status)VALUES(%s,%s,%s,%s)"
values=[(1,25000.00,'2026-06-15','Paid'),(2,18000.00,'2026-06-20','Pending'),(3,22000.00,'2026-06-25','Paid'),(4,19500.00,'2026-06-18','Pending'),(5,27000.00,'2026-06-30','Paid'),(6,21000.00,'2026-07-05','Pending'),(7,23000.00,'2026-07-10','Paid'),(8,17500.00,'2026-07-12','Pending'),(9,26000.00,'2026-07-15','Paid'),(10,20000.00,'2026-07-20','Pending')]
cursor.executemany(query,values)
conn.commit()

