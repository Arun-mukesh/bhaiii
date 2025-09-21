from tkinter import *
# from customtkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import ctypes
import sys
import os


class student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)
        self.root.title("Face Recognition System")
        self.root.configure(bg="#121212")




        # Disable maximize/minimize on Windows (best-effort)
        if sys.platform.startswith("win"):
            try:
                hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
                style = ctypes.windll.user32.GetWindowLongPtrW(hwnd, -16)
                style &= ~0x00010000  # WS_MAXIMIZEBOX
                style &= ~0x00020000  # WS_MINIMIZEBOX
                ctypes.windll.user32.SetWindowLongPtrW(hwnd, -16, style)
                ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0027)
            except Exception:
                pass

        # ---------- Variables ----------
        self.var_dept = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_student_id = StringVar()
        self.var_Student_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.photo_sample_var = StringVar(value="no")

        # ---------- Main frame with scroll ----------
        main_frame = Frame(self.root)
        main_frame.pack(fill=BOTH, expand=1)

        my_canvas = Canvas(main_frame, bg="black")
        my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

        my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
        my_scrollbar.pack(side=RIGHT, fill=Y)

        my_canvas.configure(yscrollcommand=my_scrollbar.set)
        my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))

        # Load images - use Image.LANCZOS fallback for compatibility
        try:
            resample = Image.Resampling.LANCZOS
        except Exception:
            resample = Image.LANCZOS

        # Background image on canvas
        try:
            img3 = Image.open(r"./pic/multpeople1.jpg").resize((1280, 900), resample)
            self.photoimg3 = ImageTk.PhotoImage(img3)
            my_canvas.create_image(0, 0, image=self.photoimg3, anchor="nw")
        except Exception:
            # If image missing, ignore - ensures UI still loads
            pass

        # Content frame inside canvas
        content_frame = Frame(my_canvas, bg="#0f1724")
        my_canvas.create_window((0, 0), window=content_frame, anchor="nw")
        content_frame.config(width=1280, height=900)

        # Cross-platform mouse wheel support
        def _on_mousewheel(event):
            if event.num == 5 or event.delta == -120:
                my_canvas.yview_scroll(1, "units")
            elif event.num == 4 or event.delta == 120:
                my_canvas.yview_scroll(-1, "units")
            else:
                # On Windows, event.delta will be multiples of 120
                if hasattr(event, "delta"):
                    if event.delta < 0:
                        my_canvas.yview_scroll(1, "units")
                    else:
                        my_canvas.yview_scroll(-1, "units")

        my_canvas.bind_all("<MouseWheel>", _on_mousewheel)
        my_canvas.bind_all("<Button-4>", _on_mousewheel)
        my_canvas.bind_all("<Button-5>", _on_mousewheel)

        # Top images (safe-guard if images missing)
        try:
            img = Image.open(r"./pic/multpeople1.jpg").resize((427, 130), resample)
            self.photoimg = ImageTk.PhotoImage(img)
            f_lbl = Label(content_frame, image=self.photoimg)
            f_lbl.place(x=0, y=0, width=427, height=130)
        except Exception:
            pass

        try:
            img1 = Image.open(r"./pic/multpeople2.jpg").resize((427, 130), resample)
            self.photoimg1 = ImageTk.PhotoImage(img1)
            f_lbl1 = Label(content_frame, image=self.photoimg1, bg="black")
            f_lbl1.place(x=427, y=0, width=427, height=130)
        except Exception:
            pass

        try:
            img2 = Image.open(r"./pic/multpeople3.jpg").resize((427, 130), resample)
            self.photoimg2 = ImageTk.PhotoImage(img2)
            f_lbl2 = Label(content_frame, image=self.photoimg2)
            f_lbl2.place(x=852, y=0, width=427, height=130)
        except Exception:
            pass

        # Title label
        title_lbl = Label(content_frame, text="STUDENT MANAGEMENT SYSTEM ",
                          font=("Segoe UI", 24, "bold"), bg="#0f1724", fg="#00B4D8")
        title_lbl.place(x=0, y=130, width=1280, height=55)

        main_frame1 = Frame(content_frame, bd=2, bg="#0f1724")
        main_frame1.place(x=5, y=190, width=1250, height=800)

        # Left frame
        Left_frame = LabelFrame(main_frame1, bd=2, relief=RIDGE, text="Student Details",
                                font=("Segoe UI", 12, "bold"),bg="#1E1E2F", fg="#00B4D8")
        Left_frame.place(x=10, y=0, width=617, height=700)

        # left image
        try:
            img_left = Image.open(r"./pic/multpeople3.jpg").resize((610, 130), resample)
            self.photoimg_left = ImageTk.PhotoImage(img_left)
            f_lbl2 = Label(Left_frame, image=self.photoimg_left)
            f_lbl2.place(x=5, y=0, width=590, height=130)
        except Exception:
            pass

        Curr_Course_frame = LabelFrame(Left_frame, bd=2, relief=RIDGE, text="Current Course Details",
                                       font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Curr_Course_frame.place(x=5, y=140, width=606, height=100)

        # Department
        dept_label = Label(Curr_Course_frame, text="Department :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        dept_label.grid(row=0, column=0, padx=15, pady=5, sticky='w')

        dept_combo = ttk.Combobox(Curr_Course_frame, textvariable=self.var_dept, font=("Segoe UI", 10),
                                  width=17, state="readonly", foreground="gray")
        dept_combo["values"] = ("select department", "IT", "FINANCE")
        dept_combo.current(0)
        dept_combo.grid(row=0, column=1, padx=2, pady=5, sticky="w")

        # Course
        course_label = Label(Curr_Course_frame, text="Course :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        course_label.grid(row=0, column=2, padx=30, pady=5, sticky='w')

        course_combo = ttk.Combobox(Curr_Course_frame, textvariable=self.var_course, font=("Segoe UI", 10),
                                    width=17, state="readonly", foreground="gray")
        course_combo["values"] = ("select Course ", "AI", "DS", "IT", "BAF", "BBA", "BCA", "MCA", "MBA", "BCOM")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=0, pady=5, sticky="w")

        # Year
        year_label = Label(Curr_Course_frame, text="Year :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        year_label.grid(row=1, column=0, padx=15, pady=5, sticky='w')

        year_combo = ttk.Combobox(Curr_Course_frame, textvariable=self.var_year, font=("Segoe UI", 10),
                                  width=17, state="readonly", foreground="gray")
        year_combo["values"] = ("select Year", "2020-21", "2021-22", "2022-23", "2023-24", "2024-25", "2025-26")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=2, pady=5, sticky="w")

        # Semester
        semester_label = Label(Curr_Course_frame, text="Semester :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        semester_label.grid(row=1, column=2, padx=30, pady=5, sticky='w')

        semester_combo = ttk.Combobox(Curr_Course_frame, textvariable=self.var_semester,
                                      font=("Segoe UI", 10), width=17, state="readonly", foreground="gray")
        semester_combo["values"] = ("select Semester ", "Sem-I", "Sem-II")
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=0, pady=5, sticky="w")

        # Student details frame
        student_detl_frame = LabelFrame(Left_frame, bd=2, relief=RIDGE, pady=2, text="Student Details",
                                        font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        student_detl_frame.place(x=5, y=260, width=606, height=412)

        # Student ID
        StudentID_label = Label(student_detl_frame, text="Student ID :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        StudentID_label.grid(row=0, column=0, padx=15, pady=0, sticky='w')
        StudentID_entry = ttk.Entry(student_detl_frame, width=15, textvariable=self.var_student_id,
                                    font=("Segoe UI", 10, "bold"))
        StudentID_entry.grid(row=0, column=1, padx=0, pady=0, sticky="w")

        # Name
        Studentname_label = Label(student_detl_frame, text="Student Name :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentname_label.grid(row=0, column=2, padx=15, pady=0, sticky='w')
        Studentname_entry = ttk.Entry(student_detl_frame, width=14, textvariable=self.var_Student_name,
                                      font=("Segoe UI", 10, "bold"))
        Studentname_entry.grid(row=0, column=3, padx=0, pady=0, sticky="w")

        # Division
        Studentdiv_label = Label(student_detl_frame, text="Student Div :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentdiv_label.grid(row=1, column=0, padx=15, pady=10, sticky='w')

        Studentdiv_combo = ttk.Combobox(student_detl_frame, textvariable=self.var_div,
                                        font=("Segoe UI", 10, "bold"), width=15, state="readonly",
                                        foreground="black")
        Studentdiv_combo["values"] = ("select Division ", "A", "B", "C", "D", "E", "F")
        Studentdiv_combo.current(0)
        Studentdiv_combo.grid(row=1, column=1, padx=2, pady=10, sticky="w")

        # Roll
        Studentroll_label = Label(student_detl_frame, text="Roll No. :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentroll_label.grid(row=1, column=2, padx=15, pady=10, sticky='w')
        Studentroll_entry = ttk.Entry(student_detl_frame, textvariable=self.var_roll, width=14,
                                      font=("Segoe UI", 10, "bold"))
        Studentroll_entry.grid(row=1, column=3, padx=0, pady=10, sticky="w")

        # Gender
        StudentGender_label = Label(student_detl_frame, text="Student Gender :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        StudentGender_label.grid(row=2, column=0, padx=15, pady=10, sticky='w')
        StudentGender_combo = ttk.Combobox(student_detl_frame, textvariable=self.var_gender,
                                           font=("Segoe UI", 10, "bold"), width=15, state="readonly",
                                           foreground="black")
        StudentGender_combo["values"] = ("select Gender ", "Male", "Female", "Other")
        StudentGender_combo.current(0)
        StudentGender_combo.grid(row=2, column=1, padx=2, pady=10, sticky="w")

        # DOB
        StudentDOB_label = Label(student_detl_frame, text="Student DOB :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        StudentDOB_label.grid(row=2, column=2, padx=15, pady=10, sticky='w')
        StudentDOB_entry = ttk.Entry(student_detl_frame, textvariable=self.var_dob, width=14,
                                     font=("Segoe UI", 10, "bold"))
        StudentDOB_entry.grid(row=2, column=3, padx=0, pady=10, sticky="w")

        # Email
        Studentemail_label = Label(student_detl_frame, text="Student Email :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentemail_label.grid(row=3, column=0, padx=15, pady=10, sticky='w')
        Studentemail_entry = ttk.Entry(student_detl_frame, textvariable=self.var_email, width=14,
                                       font=("Segoe UI", 10, "bold"))
        Studentemail_entry.grid(row=3, column=1, padx=2, pady=10, sticky="w")

        # Phone
        Studentphone_label = Label(student_detl_frame, text="Student Phone no. :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentphone_label.grid(row=3, column=2, padx=15, pady=10, sticky='w')
        Studentphone_entry = ttk.Entry(student_detl_frame, textvariable=self.var_phone, width=14,
                                       font=("Segoe UI", 10, "bold"))
        Studentphone_entry.grid(row=3, column=3, padx=0, pady=10, sticky="w")

        # Teacher
        Studentteacher_label = Label(student_detl_frame, text="Teacher Incharge :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Studentteacher_label.grid(row=4, column=0, padx=15, pady=10, sticky='w')
        Studentteacher_entry = ttk.Entry(student_detl_frame, textvariable=self.var_teacher, width=15,
                                         font=("Segoe UI", 10, "bold"))
        Studentteacher_entry.grid(row=4, column=1, padx=2, pady=10, sticky="w")

        # Address
        StudentAdd_label = Label(student_detl_frame, text="Student Address :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        StudentAdd_label.grid(row=5, column=0, padx=15, pady=10, sticky='w')
        StudentAdd_entry = ttk.Entry(student_detl_frame, textvariable=self.var_address, width=45,
                                     font=("Segoe UI", 10, "bold"))
        StudentAdd_entry.grid(row=5, column=1, columnspan=3, padx=2, ipady=8, pady=10, sticky="w")

        # Photo sample radio buttons
        Radiobutton1 = ttk.Radiobutton(student_detl_frame, text="Take Photo Sample", variable=self.photo_sample_var,
                                      value="yes")
        Radiobutton1.grid(row=6, column=0, pady=10)
        Radiobutton2 = ttk.Radiobutton(student_detl_frame, text="No Photo Sample", variable=self.photo_sample_var,
                                      value="no")
        Radiobutton2.grid(row=6, column=1, pady=10)

        # Buttons frame
        btn_frame = Frame(student_detl_frame, bd=2, relief=RIDGE,bg="#0f1724")
        btn_frame.place(x=2, y=310, width=580, height=80)

        save_btn = Button(btn_frame, text="Save", command=self.add_data, width=13, 
                          font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        save_btn.grid(row=0, column=0, padx=7, pady=5)


        # save_btn = customtkinter.CTkButton(btn_frame, text="Save", command=self.add_data, width=130,
        #                           corner_radius=10, font=("Segoe UI", 10, "bold"),
        #                           fg_color="blue", text_color="white")
        # save_btn.grid(row=0, column=0, padx=7, pady=5)


        update_btn = Button(btn_frame, text="Update", command=self.update, width=13,
                            font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        update_btn.grid(row=0, column=1, padx=7, pady=5)

        delete_btn = Button(btn_frame, text="Delete", command=self.delete, width=13,
                            font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        delete_btn.grid(row=0, column=2, padx=7, pady=5)

        Reset_btn = Button(btn_frame, text="Reset", command=self.reset, width=13,
                           font=("Segoe UI", 10, "bold"),         bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        Reset_btn.grid(row=0, column=3, padx=7, pady=5)

        update_photo_btn = Button(btn_frame, text="Take photo Sample", command=self.generate_dataset, width=30,
                                  font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        update_photo_btn.grid(row=1, column=0, columnspan=2, padx=7, pady=5)

        Take_photo_btn = Button(btn_frame, text="Update photo Sample", command=self.generate_dataset, width=30,
                                font=("Segoe UI", 10, "bold"),         bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        Take_photo_btn.grid(row=1, column=2, columnspan=2, padx=7, pady=5)

        # Right frame
        Right_frame = LabelFrame(main_frame1, bd=2, relief=RIDGE, text="Student Details",
                                 font=("Segoe UI", 12, "bold"),bg="#1E1E2F", fg="#00B4D8")
        Right_frame.place(x=630, y=0, width=610, height=700)

        try:
            img_Right = Image.open(r"./pic/multpeople3.jpg").resize((610, 130), resample)
            self.photoimg_Right = ImageTk.PhotoImage(img_Right)
            f_lbl2 = Label(Right_frame, image=self.photoimg_Right)
            f_lbl2.place(x=5, y=0, width=590, height=130)
        except Exception:
            pass

        # Search frame
        search_frame = LabelFrame(Right_frame, bd=2, relief=RIDGE, pady=2, text="Search System ",
                                  font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        search_frame.place(x=5, y=140, width=590, height=80)

        Searchbar_label = Label(search_frame, text=" Search By :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        Searchbar_label.grid(row=0, column=0, padx=10, pady=5, sticky='w')

        self.search_combo = ttk.Combobox(search_frame, font=("Segoe UI", 11), width=14, state="readonly",
                                         foreground="gray")
        self.search_combo["values"] = ("Select  ", "Roll no.", "Phone no.", "Student ID")
        self.search_combo.current(0)
        self.search_combo.grid(row=0, column=1, padx=0, pady=5, sticky="w")

        self.search_entry = ttk.Entry(search_frame, width=14, font=("Segoe UI", 11, "bold"))
        self.search_entry.grid(row=0, column=2, padx=5, pady=5, sticky="w")

        Search_btn = Button(search_frame, text="Search", command=self.search, width=10,
                            font=("Segoe UI", 10, "bold"),
                              bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        Search_btn.grid(row=0, column=3, padx=5, pady=5)

        Show_all_btn = Button(search_frame, text="Show All", command=self.data_fetch, width=10,
                              font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        Show_all_btn.grid(row=0, column=4, padx=2, pady=5)




        style = ttk.Style()
        style.theme_use("clam")  # Use 'clam' to allow color changes
        style.configure("Treeview",
                background="#1E1E2F",      # Table background
                foreground="white",        # Text color
                fieldbackground="#1E1E2F", # Background for empty fields
                rowheight=25)
        style.map("Treeview",
          background=[("selected", "#00B4D8")],
          foreground=[("selected", "black")])


        # Table frame
        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, pady=2,bg="#1E1E2F")
        table_frame.place(x=5, y=230, width=590, height=430)

        Scroll_x = Scrollbar(table_frame, orient=HORIZONTAL, width=15)
        Scroll_y = Scrollbar(table_frame, orient=VERTICAL, width=15)

        self.student_table = ttk.Treeview(table_frame,
                                          columns=("dept", "course", "year", "sem", "id", "name", "div",
                                                   "rollno", "Gender", "dob", "Email", "phone", "address", "teacher",
                                                   "photo"),
                                          xscrollcommand=Scroll_x.set, yscrollcommand=Scroll_y.set)

        Scroll_x.pack(side=BOTTOM, fill=X)
        Scroll_y.pack(side=RIGHT, fill=Y)
        Scroll_x.config(command=self.student_table.xview)
        Scroll_y.config(command=self.student_table.yview)

        # Headings
        self.student_table.heading("dept", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("rollno", text="Roll No")
        self.student_table.heading("Gender", text="Gender")
        self.student_table.heading("dob", text="Dob")
        self.student_table.heading("Email", text="Email")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="Photo")
        self.student_table["show"] = "headings"

        # Set column widths
        self.student_table.column("dept", width=80,anchor=CENTER)
        self.student_table.column("course", width=50,anchor=CENTER)
        self.student_table.column("year", width=100,anchor=CENTER)
        self.student_table.column("sem", width=100,anchor=CENTER)
        self.student_table.column("id", width=100,anchor=CENTER)
        self.student_table.column("name", width=200,anchor=CENTER)
        self.student_table.column("div", width=50,anchor=CENTER)
        self.student_table.column("rollno", width=100,anchor=CENTER)
        self.student_table.column("Gender", width=80,anchor=CENTER)
        self.student_table.column("dob", width=100,anchor=CENTER)
        self.student_table.column("Email", width=250,anchor=CENTER)
        self.student_table.column("phone", width=100,anchor=CENTER)
        self.student_table.column("address", width=250,anchor=CENTER)
        self.student_table.column("teacher", width=150,anchor=CENTER)
        self.student_table.column("photo", width=50,anchor=CENTER)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<<TreeviewSelect>>", self.get_cursor)

        # Initial fetch
        self.data_fetch()

    # ---------------------- Database operations ----------------------
    def add_data(self):
        if self.var_dept.get() == "select department" or self.var_student_id.get() == "" or self.var_Student_name.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                           database="projectdatabase")
            mycursor = conn.cursor()
            # Ensure this insert matches your DB table column order and count
            mycursor.execute(
                "INSERT INTO student (Department, course, year, semester, StudentID, Name, Division, Roll, Gender, Dob, Email, Phone, Address, Teacher, PhotoSample) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (
                    self.var_dept.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_student_id.get(),
                    self.var_Student_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.photo_sample_var.get(),
                ),
            )
            conn.commit()
            conn.close()
            self.data_fetch()
            messagebox.showinfo("Success", "Student details has been added successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)




     
         
    

    def data_fetch(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                           database="projectdatabase")
            mycursor = conn.cursor()
            mycursor.execute("SELECT * FROM student")
            data = mycursor.fetchall()
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for count, i in enumerate(data):
                 if count % 2 == 0:
                    self.student_table.insert("", END, values=i, tags=('evenrow',))
                 else:
                    self.student_table.insert("", END, values=i, tags=('oddrow',))
                
            conn.commit()
            conn.close()
            # Configure striped row colors
            self.student_table.tag_configure('evenrow', background="#1E1E2F", foreground="white")
            self.student_table.tag_configure('oddrow', background="#2C2C3A", foreground="white")

        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        selected = self.student_table.focus()
        content = self.student_table.item(selected)
        data = content.get("values", [])
        if not data:
            return

        # map values carefully (assumes DB returns columns in same order)
        try:
            self.var_dept.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_student_id.set(data[4])
            self.var_Student_name.set(data[5])
            self.var_div.set(data[6])
            self.var_roll.set(data[7])
            self.var_gender.set(data[8])
            self.var_dob.set(data[9])
            self.var_email.set(data[10])
            self.var_phone.set(data[11])
            self.var_address.set(data[12])
            self.var_teacher.set(data[13])
            photo_val = "no"
            if len(data) > 14 and data[14] is not None:
                photo_val = str(data[14]).lower()
            self.photo_sample_var.set(photo_val)
        except Exception:
            # If indexing fails, skip gracefully
            pass

    def update(self):
        if self.var_dept.get() == "select department" or self.var_student_id.get() == "" or self.var_Student_name.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return
        try:
            Update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
            if Update:
                conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                               database="projectdatabase")
                mycursor = conn.cursor()
                mycursor.execute(
                    "UPDATE student SET Department=%s, course=%s, year=%s, semester=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, Dob=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s WHERE StudentID=%s",
                    (
                        self.var_dept.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_Student_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.photo_sample_var.get(),
                        self.var_student_id.get(),
                    ),
                )
                conn.commit()
                conn.close()
                self.data_fetch()
                messagebox.showinfo("Success", "Student details successfully updated", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)

    def delete(self):
        if self.var_student_id.get() == "":
            messagebox.showerror("Error", "Student id must be required", parent=self.root)
            return
        try:
            delete = messagebox.askyesno("Student Delete Page", "Do you want to delete this student", parent=self.root)
            if delete:
                conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                               database="projectdatabase")
                mycursor = conn.cursor()
                sql = "DELETE FROM student WHERE StudentID=%s"
                val = (self.var_student_id.get(),)
                mycursor.execute(sql, val)
                conn.commit()
                conn.close()
                self.data_fetch()
                messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
            else:
                return
        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)

    def reset(self):
        self.var_dept.set("select department")
        self.var_course.set("select Course ")
        self.var_year.set("select Year")
        self.var_semester.set("select Semester ")
        self.var_student_id.set("")
        self.var_Student_name.set("")
        self.var_div.set("select Division ")
        self.var_roll.set("")
        self.var_gender.set("select Gender ")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.photo_sample_var.set("no")

    # ---------- Search ----------
    def search(self):
        key = self.search_entry.get().strip()
        criterion = self.search_combo.get()
        if key == "" or criterion == "Select  ":
            messagebox.showerror("Error", "Please select a search criterion and enter a value", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                           database="projectdatabase")
            mycursor = conn.cursor()
            if "Roll" in criterion:
                mycursor.execute("SELECT * FROM student WHERE Roll=%s", (key,))
            elif "Phone" in criterion:
                mycursor.execute("SELECT * FROM student WHERE Phone=%s", (key,))
            elif "Student ID" in criterion:
                mycursor.execute("SELECT * FROM student WHERE StudentID=%s", (key,))
            else:
                messagebox.showerror("Error", "Invalid search criterion", parent=self.root)
                conn.close()
                return
            rows = mycursor.fetchall()
            self.student_table.delete(*self.student_table.get_children())
            for r in rows:
                self.student_table.insert("", END, values=r)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)

    # ---------- Face capture ----------
    def generate_dataset(self):
        # Validate required fields
        if self.var_dept.get() == "select department" or self.var_student_id.get() == "" or self.var_Student_name.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return

        # Use the entered StudentID as the id for filenames (ensure safe filename)
        sid = str(self.var_student_id.get()).strip()
        if sid == "":
            messagebox.showerror("Error", "Invalid Student ID", parent=self.root)
            return

        # Update DB PhotoSample flag to 'yes'
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                           database="projectdatabase")
            mycursor = conn.cursor()
            mycursor.execute(
                "UPDATE student SET Department=%s, course=%s, year=%s, semester=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, Dob=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s WHERE StudentID=%s",
                (
                    self.var_dept.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_Student_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    "yes",
                    sid,
                ),
            )
            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Database Update Failed: {es}", parent=self.root)
            return

        # Prepare data directory
        data_dir = "data"
        os.makedirs(data_dir, exist_ok=True)

        # Load Haar Cascade
        cascade_path = "haarcascade_frontalface_default.xml"
        if not os.path.exists(cascade_path):
            messagebox.showerror("Error", f"Haarcascade file not found: {cascade_path}", parent=self.root)
            return

        face_classifier = cv2.CascadeClassifier(cascade_path)

        def face_cropped(img):
            if img is None:
                return None
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                return img[y:y + h, x:x + w]
            return None

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Webcam could not be opened", parent=self.root)
            return

        img_id = 0
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                face = face_cropped(frame)
                if face is not None:
                    img_id += 1
                    face_resized = cv2.resize(face, (450, 450))
                    face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
                    file_name_path = os.path.join(data_dir, f"user.{sid}.{img_id}.jpg")
                    cv2.imwrite(file_name_path, face_gray)
                    cv2.putText(face_gray, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)
                    cv2.imshow("Cropped Face", face_gray)

                # Break conditions: Enter key or 100 images
                if cv2.waitKey(1) == 13 or img_id == 50:
                    break
        except Exception as e:
            messagebox.showerror("Error", f"Error during webcam capture: {e}", parent=self.root)
        finally:
            cap.release()
            cv2.destroyAllWindows()

        # Refresh the table and inform user
        self.data_fetch()
        messagebox.showinfo("Result", "Generating data sets completed!", parent=self.root)


if __name__ == "__main__":
    
    # root = CTk()
    root = Tk()
    obj = student(root)
    root.mainloop()
