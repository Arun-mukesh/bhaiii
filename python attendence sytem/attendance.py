from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector  # SQL connector
from tkinter import messagebox
import cv2
import sys
import csv
import os
from tkinter import filedialog
import ctypes



mydata = []


class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)
        self.root.title("Face Recognition System")
        self.root.configure(bg="#121212")




        # +++++++++++++++++++++++++ text Variable++++++++++++++++++++++++++++++

        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dept = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()

        # =========================================================================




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
        title_lbl = Label(content_frame, text="ATTENDANCE BOARD ",
                          font=("Segoe UI", 24, "bold"), bg="#0f1724", fg="#00B4D8")
        title_lbl.place(x=0, y=130, width=1280, height=55)

        main_frame1 = Frame(content_frame, bd=2, bg="#0f1724")
        main_frame1.place(x=5, y=190, width=1250, height=800)

        # Left frame
        Left_frame = LabelFrame(main_frame1, bd=2, relief=RIDGE, text="Attendance Details",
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



        # Student details frame
        student_detl_frame = LabelFrame(Left_frame, bd=2, relief=RIDGE, pady=2, text="Student Details",
                                        font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        student_detl_frame.place(x=5, y=135, width=606, height=500)

        # Student ID
        attendanceID_label = Label(student_detl_frame, text="Attendance ID :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendanceID_label.grid(row=0, column=0, padx=15, pady=0, sticky='w')
        attendanceID_entry = ttk.Entry(student_detl_frame, width=15,textvariable=self.var_atten_id, 
                                    font=("Segoe UI", 10, "bold"))
        attendanceID_entry.grid(row=0, column=1, padx=0, pady=0, sticky="w")

  # Roll
        attendanceroll_label = Label(student_detl_frame, text="Roll No. :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendanceroll_label.grid(row=0, column=2, padx=15, pady=10, sticky='w')
        attendanceroll_entry = ttk.Entry(student_detl_frame, width=14,textvariable=self.var_atten_roll,
                                      font=("Segoe UI", 10, "bold"))
        attendanceroll_entry.grid(row=0, column=3, padx=0, pady=10, sticky="w")



        # # Name
        attendance_name_label = Label(student_detl_frame, text="Student Name :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendance_name_label.grid(row=1, column=0, padx=15, pady=0, sticky='w')
        attendance_name_entry = ttk.Entry(student_detl_frame, width=15,textvariable=self.var_atten_name,
                                      font=("Segoe UI", 10, "bold"))
        attendance_name_entry.grid(row=1, column=1, padx=0, pady=0, sticky="w")

  # Department
        dept_label = Label(student_detl_frame, text="Department :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        dept_label.grid(row=1, column=2, padx=15, pady=5, sticky='w')

        dept_combo = ttk.Combobox(student_detl_frame,  font=("Segoe UI", 10),textvariable=self.var_atten_dept,
                                  width=14, state="readonly", foreground="gray")
        dept_combo["values"] = ("select department", "IT", "FINANCE")
        dept_combo.current(0)
        dept_combo.grid(row=1, column=3, padx=2, pady=5, sticky="w")


     # date
        attendancedate_label = Label(student_detl_frame, text="Date :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendancedate_label.grid(row=2, column=0, padx=15, pady=10, sticky='w')
        attendancedate_entry = ttk.Entry(student_detl_frame, width=14,textvariable=self.var_atten_date,
                                       font=("Segoe UI", 10, "bold"))
        attendancedate_entry.grid(row=2, column=1, padx=2, pady=10, sticky="w")

    # time
        attendancetime_label = Label(student_detl_frame, text="Time :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendancetime_label.grid(row=2, column=2, padx=15, pady=10, sticky='w')
        attendancetime_entry = ttk.Entry(student_detl_frame, width=14,textvariable=self.var_atten_time,
                                       font=("Segoe UI", 10, "bold"))
        attendancetime_entry.grid(row=2, column=3, padx=0, pady=10, sticky="w")

       

        # attendance status
        attendance_status_label = Label(student_detl_frame, text="Status :", font=("Segoe UI", 12, "bold"),bg="#0f1724", fg="#00B4D8")
        attendance_status_label.grid(row=3, column=0, padx=15, pady=10, sticky='w')

        attendance_status_combo = ttk.Combobox(student_detl_frame,
                                        font=("Segoe UI", 10, "bold"), width=15, state="readonly",textvariable=self.var_atten_attendance,
                                        foreground="black")
        attendance_status_combo["values"] = ("Mark ", "Absent", "Present")
        attendance_status_combo.current(0)
        attendance_status_combo.grid(row=3, column=1, padx=2, pady=10, sticky="w")

# Buttons frame
        btn_frame = Frame(student_detl_frame, bd=2, relief=RIDGE,bg="#0f1724")
        btn_frame.place(x=10, y=250, width=580, height=80)

        import_btn = Button(btn_frame, text="Import Csv",command=self.importCsv,  width=15, 
                          font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        import_btn.grid(row=0, column=0, padx=7, pady=5)


 

        export_btn = Button(btn_frame, text="Export Csv",  width=15,
                            font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", command=self.exportCsv, activeforeground="white",
                   relief=FLAT)
        export_btn.grid(row=0, column=1, padx=7, pady=5)

        update_btn = Button(btn_frame, text="Update",  width=15,
                            font=("Segoe UI", 10, "bold"),          bg="#00B4D8", fg="white",command=self.update_data  ,
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT)
        update_btn.grid(row=0, column=2, padx=7, pady=5)

        Reset_btn = Button(btn_frame, text="Reset",  width=15,
                           font=("Segoe UI", 10, "bold"),         bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",command=self.reset_data,
                   relief=FLAT)
        Reset_btn.grid(row=0, column=3, padx=7, pady=5)


         # Right frame
        Right_frame = LabelFrame(main_frame1, bd=2, relief=RIDGE, text="Attendance Details",
                                 font=("Segoe UI", 12, "bold"),bg="#1E1E2F", fg="#00B4D8")
        Right_frame.place(x=630, y=0, width=610, height=700)


 # Table frame
        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, pady=2,bg="#1E1E2F")
        table_frame.place(x=5, y=5, width=590, height=630)

        Scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        Scroll_y =ttk.Scrollbar(table_frame, orient=VERTICAL)

# ======================================================== customization of table ===================================

        style = ttk.Style()
        style.theme_use("default")   # force custom styling (instead of system theme)

        style.configure("Treeview",
                        background="#1E1E2F",   # row background
                        foreground="white",     
                          border=1, bordercolor="gray",
                        
                        rowheight=25,
                        fieldbackground="#1E1E2F")  # background behind rows

        style.map("Treeview",
                  background=[("selected", "#00B4D8")],   # selection color
                  foreground=[("selected", "black")])     # selection text color

        style.configure("Treeview.Heading",
                        background="#0f1724",   # header background
                        foreground="#00B4D8",   # header text color
                        font=("Segoe UI", 11, "bold"))
        
        # ---------------- Create Treeview ----------------
        self.attendanceReport_table = ttk.Treeview(table_frame,
                                           style="Custom.Treeview",
                                           columns=("id","roll","name","dept","time","date","status"),
                                           xscrollcommand=Scroll_x.set,
                                           yscrollcommand=Scroll_y.set)
        # ---------------- Create Treeview ----------------
        self.attendanceReport_table = ttk.Treeview(
            table_frame,
            style="Custom.Treeview",   # 👈 keep this
            columns=("id", "roll", "name", "dept", "time", "date", "status"),
            xscrollcommand=Scroll_x.set,
            yscrollcommand=Scroll_y.set
        )

# ======================================================== customization of table ===================================



        self.attendanceReport_table = ttk.Treeview(table_frame,
                                          columns=("id", "roll", "name", "dept", "time", "date", "status"),
                                          xscrollcommand=Scroll_x.set, yscrollcommand=Scroll_y.set)

        Scroll_x.pack(side=BOTTOM, fill=X)
        Scroll_y.pack(side=RIGHT, fill=Y)
        Scroll_x.config(command=self.attendanceReport_table.xview)
        Scroll_y.config(command=self.attendanceReport_table.yview)

        # Define column headings
        self.attendanceReport_table.heading("id", text="Attendance ID")
        self.attendanceReport_table.heading("roll", text="Roll No.")
        self.attendanceReport_table.heading("name", text="Name")
        self.attendanceReport_table.heading("dept", text="Department")
        self.attendanceReport_table.heading("time", text="Time")
        self.attendanceReport_table.heading("date", text="Date")
        self.attendanceReport_table.heading("status", text="Status")
        self.attendanceReport_table["show"] = "headings"

        # Define column sizes
        self.attendanceReport_table.column("id", width=120, anchor=CENTER)
        self.attendanceReport_table.column("roll", width=100, anchor=CENTER)
        self.attendanceReport_table.column("name", width=120, anchor=CENTER)
        self.attendanceReport_table.column("dept", width=120, anchor=CENTER)
        self.attendanceReport_table.column("time", width=100, anchor=CENTER)
        self.attendanceReport_table.column("date", width=100, anchor=CENTER)
        self.attendanceReport_table.column("status", width=100, anchor=CENTER)

        # Pack the table so it's visible
        self.attendanceReport_table.pack(fill=BOTH, expand=1)
        self.attendanceReport_table.bind("<ButtonRelease>", self.get_cursor)


    # =========================================fetch data from csv file and display in table========================= 

    def fetchData(self,rows):
        self.attendanceReport_table.delete(*self.attendanceReport_table.get_children()) 
        for i in rows:
            self.attendanceReport_table.insert("", END, values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", 
                                         filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)


    # =========================================Export data from csv file and display in table=========================
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No Data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV",
                                               filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Exported", "Your data exported to " + os.path.basename(fln) + " successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due To :{str(es)}", parent=self.root)

    # ---------------- fetch data in entry field  ----------------
    def get_cursor(self, event=""):
        cursor_row = self.attendanceReport_table.focus()
        content = self.attendanceReport_table.item(cursor_row)
        rows = content["values"]

        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dept.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])

# "=========================== Update data ============================="
    def update_data(self):
        if (self.var_atten_id.get() == "" or self.var_atten_roll.get() == "" or 
            self.var_atten_name.get() == "" or self.var_atten_dept.get() == "" or 
            self.var_atten_time.get() == "" or self.var_atten_date.get() == "" or 
            self.var_atten_attendance.get() == ""):
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        try:
            # confirm update
            Update = messagebox.askyesno("Update", "Do you want to update this record?", parent=self.root)
            if Update > 0:
                selected_item = self.attendanceReport_table.focus()
                if not selected_item:
                    messagebox.showerror("Error", "No record selected", parent=self.root)
                    return
                
                # get index of selected row
                index = self.attendanceReport_table.index(selected_item)

                # create updated row
                updated_row = [
                    self.var_atten_id.get(),
                    self.var_atten_roll.get(),
                    self.var_atten_name.get(),
                    self.var_atten_dept.get(),
                    self.var_atten_time.get(),
                    self.var_atten_date.get(),
                    self.var_atten_attendance.get()
                ]

                # update in mydata list
                mydata[index] = updated_row

                # refresh table
                self.fetchData(mydata)

                # also update in CSV file (overwrite existing file)
                fln = filedialog.asksaveasfilename(
                    initialdir=os.getcwd(),
                    title="Save Updated CSV",
                    filetypes=(("CSV File", "*.csv"), ("All File", "*.*")),
                    parent=self.root
                )
                if fln:
                    with open(fln, mode="w", newline="") as myfile:
                        exp_write = csv.writer(myfile, delimiter=",")
                        for row in mydata:
                            exp_write.writerow(row)

                messagebox.showinfo("Success", "Record updated successfully!", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

# "=========================== reset data ============================="

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dept.set("select department")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("Mark ")

if __name__ == "__main__":
    
    # root = CTk()
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
