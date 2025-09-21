
# harsh code   33333333


from tkinter import *
from tkinter import ttk
from customtkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import ctypes # for no maximize and minimize
import sys # for no maximize and minimize
import  mysql.connector
from studentpage import student
from attendance import Attendance
from face_recognition import Face_Recognition
import os
from train import Train
import cv2




def main():
    win=Tk()
    app=Login_Window(win)
    win.mainloop()

class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)  # Disable resizing (no maximize or resize)

        self.root.title("Login Window")
        
    
#//////////////////////////////////// Maximize Minimize code //////////////////////////////////////////// 
        if sys.platform.startswith("win32"):
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            style = ctypes.windll.user32.GetWindowLongPtrW(hwnd, -16)
            # Disable maximize and minimize buttons
            style &= ~0x00010000  # WS_MAXIMIZEBOX
            style &= ~0x00020000  # WS_MINIMIZEBOX
            ctypes.windll.user32.SetWindowLongPtrW(hwnd, -16, style)
            ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0027)

            self.root.bind("<F11>", lambda e: "break")
            self.root.bind("<Control-Key-F>", lambda e: "break")

#//////////////////////////////////// Maximize Minimize code //////////////////////////////////////////// 
        # Background Image

    


# Background Image
        img = Image.open(r"./pic/loginbg.jpg")
        img = img.resize((1280, 720), Image.Resampling.LANCZOS)   # Resize to window size
        self.bg = ImageTk.PhotoImage(img)

        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)



        # img = Image.open(r"./pic/loginbg.jpg")
        # self.bg = ImageTk.PhotoImage(img)
        # lbl_bg = Label(self.root, image=self.bg)
        # lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)



        # self.bg = ImageTk.PhotoImage(file=r"./pic/loginbg.jpg" )  ################## BG IMAGE PATH ##################
        # lbl_bg = Label(self.root, image=self.bg)
        # lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

    #     # Main frame for scrollbarc
    #     main_frame = Frame(self.root)
    #     main_frame.pack(fill=BOTH, expand=1)

    #     # Canvas for scrolling
    #     my_canvas = Canvas(main_frame, bg="#0f1724")
    #     my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

    #     # Scrollbar
    #     my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
    #     my_scrollbar.pack(side=RIGHT, fill=Y)

    #     my_canvas.configure(yscrollcommand=my_scrollbar.set)
    #     my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))

    #     # Content frame inside canvas
    #     content_frame = Frame(my_canvas, bg="#0f1724")
    #     my_canvas.create_window((0, 0), window=content_frame, anchor="nw")

    #     # !!! This is the key line to make scrolling work with .place() !!!
    #     content_frame.config(width=1280, height=800)  # Set height > 720



    # # Enable mouse wheel scrolling (cross-platform)
    #     def _on_mousewheel(event):
    #         if event.num == 5 or event.delta == -120:
    #             my_canvas.yview_scroll(1, "units")
    #         elif event.num == 4 or event.delta == 120:
    #             my_canvas.yview_scroll(-1, "units")
    #     my_canvas.bind_all("<MouseWheel>", _on_mousewheel)      # Windows and Mac
    #     my_canvas.bind_all("<Button-4>", _on_mousewheel)        # Linux scroll up
    #     my_canvas.bind_all("<Button-5>", _on_mousewheel)        # Linux scroll down





        # Login Frame
        frame = Frame(self.root, bg="#0f1724")
        frame.place(x=500, y=100, width=340, height=450)

        img1 = Image.open(r"./pic/logintop.png")
        img1 = img1.resize((100, 100), Image.Resampling.LANCZOS) ################### LOGO IMAGE PATH ##################
        self.photoImage1 = ImageTk.PhotoImage(img1)
        labelImg1 = Label(frame, image=self.photoImage1, bg="#0f1724", borderwidth=0)
        labelImg1.place(x=120, y=10, width=100, height=100)

        get_str = Label(frame, text="Get Started", font=("Segoe UI", 20, "bold"),fg="#00B4D8", bg="#0f1724")
        get_str.place(x=95, y=120)

        # Username
        username_lbl = Label(frame, text="Username", font=("Segoe UI", 15, "bold"), fg="#00B4D8", bg="#0f1724")
        username_lbl.place(x=70, y=155)

        self.username_entry = ttk.Entry(frame, font=("Segoe UI", 15, "bold"))
        self.username_entry.place(x=40, y=185, width=270)

        # Password
        password_lbl = Label(frame, text="Password", font=("Segoe UI", 15, "bold"),fg="#00B4D8", bg="#0f1724")
        password_lbl.place(x=70, y=220)

        self.password_entry = ttk.Entry(frame, font=("Segoe UI", 15, "bold"), show="*")
        self.password_entry.place(x=40, y=250, width=270)

        img2 = Image.open(r"./pic/user.png")
        img2 = img2.resize((20, 20), Image.Resampling.LANCZOS) ################### LOGO IMAGE PATH ##################
        self.photoImage2 = ImageTk.PhotoImage(img2)
        labelImg2 = Label(frame, image=self.photoImage2, bg="#0f1724", borderwidth=0)
        labelImg2.place(x=40, y=157, width=25, height=25)

        ## icon for password
        img3 = Image.open(r"./pic/password.png")
        img3 = img3.resize((20, 20), Image.Resampling.LANCZOS) ################### LOGO IMAGE PATH ##################
        self.photoImage3 = ImageTk.PhotoImage(img3)
        labelImg3 = Label(frame, image=self.photoImage3, bg="#0f1724", borderwidth=0)
        labelImg3.place(x=40, y=223, width=25, height=25)


        # Login Button
        loginbtn = Button(frame, text="Login", command=self.login,
                   font=("Segoe UI", 14, "bold"),
                   bg="#00B4D8", fg="white",   # bright cyan
                   activebackground="#0096c7", activeforeground="white",
                   relief=FLAT, cursor="hand2")

        loginbtn.place(x=110, y=300, width=120, height=35)

        
        # Register Button
        registerbtn = Button(frame, text="New User Register", command=self.register_window, font=("Segoe UI", 10, "bold"),
                             borderwidth=0, fg="#00B4D8" ,bg="#0f1724", cursor="hand2")
        registerbtn.place(x=15, y=350, width=160)

        # Forget Button
        forgetbtn = Button(frame, text="Forget Password",command=self.forget_password_window, font=("Segoe UI", 10, "bold"),
                           borderwidth=0, fg="#00B4D8",bg="#0f1724", cursor="hand2")
        forgetbtn.place(x=10, y=380, width=160)

####################### login btn function 
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Please Enter Username and Password")

        elif username == "harsh" and password == "ayush":
            messagebox.showinfo("Success", f"Welcome {username.capitalize()} to Face CMS \n\n - Made with ❤ and excellence by KlubKonnect & Team ")
        else:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="harshvardhan",
                database="projectdatabase"
            )
            my_cursor = conn.cursor() 
            my_cursor.execute("SELECT * FROM register WHERE email=%s AND password=%s", 
                              (username, password))
            # my_cursor.execute("select * from register where email=%s and password=%s", 
            #                   self.var_email.get(), self.var_password.get())
            
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showinfo("Error",'Invalid Username or Password')
            else:
               open_main = messagebox.askyesno("YesNo", "Access only Admin")
               if open_main > 0:
                   self.new_window = Toplevel(self.root)
                   self.app = Face_Recognition_System(self.new_window)
               else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()

    def forget_password_window(self):
        if self.username_entry.get() == "":
            messagebox.showerror("Error", "Please Enter the Email Address : to reset password")
        else :
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="harshvardhan",
                database="projectdatabase"
            )
            my_cursor = conn.cursor()
            query = "select * from register where email=%s"
            value = (self.username_entry.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            print(row)
            if row == None:
                messagebox.showerror("Error", "Please Enter the Valid Email Address : to reset password")
            else:
               

                self.root2 = Toplevel()
                self.root2.title("Forget Password")
                
                self.root2.geometry("340x450+500+100")
                self.root2.resizable(False, False)
        
                lbl = Label(self.root2, text="Forget Password", font=("Segoe UI", 20, "bold"), fg="#00B4D8", bg="#0f1724") 
                lbl.place(x=0, y=10, relwidth=1)

                security_Question = Label(self.root2, text="Select Security Questions :", 
                                  font=("Segoe UI", 15, "bold"), 
                                  bg="#0f1724", fg="#00B4D8")
                security_Question.place(x=50, y=80)

                self.combo_security_Question = ttk.Combobox(self.root2, 
                                                            font=("Segoe UI", 15, "bold"), state="readonly")
                self.combo_security_Question["values"] = ("Select", "Your Birth Place", "Your Girlfriend name", "Your Pet Name")
                self.combo_security_Question.place(x=50, y=110, width=250)
                self.combo_security_Question.current(0)

                security_Answer = Label(self.root2, text="Security Answer :", 
                                        font=("Segoe UI", 15, "bold"), 
                                        bg="#0f1724", fg="#00B4D8")
                security_Answer.place(x=50, y=150)

                self.txt_security = ttk.Entry(self.root2,
                                            font=("Segoe UI", 15))
                self.txt_security.place(x=50, y=180, width=250)



                new_password = Label(self.root2, text="New Password :", 
                                        font=("Segoe UI", 15, "bold"), 
                                        bg="#0f1724", fg="#00B4D8")
                new_password.place(x=50, y=220)

                self.txt_newpass = ttk.Entry(self.root2,
                                            font=("Segoe UI", 15))
                self.txt_newpass.place(x=50, y=250, width=250) #krishnapandey1296@gmail.com


                btn = Button(self.root2, text="Reset", font=("Segoe UI", 15, "bold"),
                                bd=3, relief=RIDGE,
                                command=self.reset_pass,
                                fg="#00B4D8", bg="#e63946"
                                # , activeforeground="White", activebackground="red"
                               )
                btn.place(x=110, y=290, width=120, height=35)

        ################### forget password function###########################
    def reset_pass(self):
            if self.combo_security_Question.get() == "Select":
                messagebox.showerror("Error", "Select the Security Question",parent=self.root2)
            elif self.txt_security.get() == "":
                messagebox.showerror("Error", "Please Enter the Security Answer",parent=self.root2)
            elif self.txt_newpass.get() == "":
                messagebox.showerror("Error", "Please Enter the New Password",parent=self.root2)
            else:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="harshvardhan",
                    database="projectdatabase"
                )
                my_cursor = conn.cursor()
                query = ("select * from register where email=%s and securityQ=%s and securityA=%s")
                value = (self.username_entry.get(), self.combo_security_Question.get(), self.txt_security.get())
                my_cursor.execute(query, value)
                row = my_cursor.fetchone()
                if row == None:
                    messagebox.showerror("Error", "Please Enter the Correct Security Answer",parent=self.root2)
                else:
                    query = ("update register set password=%s where email=%s")
                    value = (self.txt_newpass.get(), self.username_entry.get())
                    my_cursor.execute(query, value)

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Info", "Your Password has been reset, please login with new password",parent=self.root2)
                    self.root2.destroy()

              
        # else:
        #     messagebox.showerror("Invalid", "Invalid Username or Password")



    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)



######################################################## REGISTRATION WINDOW  #######################################################################################



class Register:
    def __init__(self, root):      # register window
        self.root = root
        self.root.title("Register")
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False) 

        #//////////////////////////////////// Maximize Minimize code //////////////////////////////////////////// 
        if sys.platform.startswith("win32"):
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            style = ctypes.windll.user32.GetWindowLongPtrW(hwnd, -16)
            # Disable maximize and minimize buttons
            style &= ~0x00010000  # WS_MAXIMIZEBOX
            style &= ~0x00020000  # WS_MINIMIZEBOX
            ctypes.windll.user32.SetWindowLongPtrW(hwnd, -16, style)
            ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0027)

            self.root.bind("<F11>", lambda e: "break")
            self.root.bind("<Control-Key-F>", lambda e: "break")

#//////////////////////////////////// Maximize Minimize code //////////////////////////////////////////// 

        # ==================variables==================
        self.var_firstname = StringVar()
        self.var_lastname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQuestion = StringVar()
        self.var_securityAnswer = StringVar()
        self.var_password = StringVar()
        self.var_confirmpassword = StringVar()

        # =================bg image=================
        bg_img = Image.open(r"./pic/loginbg.jpg")
        bg_img = bg_img.resize((1280, 720), Image.Resampling.LANCZOS)   # Resize to window size
        self.bg = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.bg)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)


        
        # bg_img = Image.open(r"./pic/login.jpg")
        
        # self.bg = ImageTk.PhotoImage(bg_img)
       
        # ==================left side image============
        left_img = Image.open(r"./pic/registerleft.jpg")
        left_img = left_img.resize((470, 550), Image.Resampling.LANCZOS)
        self.bg1 = ImageTk.PhotoImage(left_img)
        left_label = Label(self.root, image=self.bg1)
        left_label.place(x=50, y=100, width=470, height=550)

        #====================Frame for detailes===========
        frame = Frame(self.root, bg="#0f1724")
        frame.place(x=520, y=100, width=700, height=550)

        #===============Main Frame==============
        register_lbl = Label(frame, text="REGISTER HERE", 
                             font=("Segoe UI", 20, "bold"),
                             fg="#00B4D8", bg="#0f1724")
        register_lbl.place(x=20, y=20)

        #==============Label and entry==========
        # Row 1
        firstname = Label(frame, text="First Name:", font=("Segoe UI",15,"bold"), 
                          fg="#00B4D8", bg="#0f1724")
        firstname.place(x=50, y=100)

        firstname_entry = ttk.Entry(frame, textvariable=self.var_firstname, 
                                    font=("Segoe UI",15,"bold"))
        firstname_entry.place(x=50, y=130, width=250)

        lastname = Label(frame, text="Last Name:", 
                         font=("Segoe UI", 15, "bold"), 
                         fg="#00B4D8", bg="#0f1724")
        lastname.place(x=370, y=100)

        self.text_lastname = ttk.Entry(frame, textvariable=self.var_lastname,
                                       font=("Segoe UI",15,"bold"))
        self.text_lastname.place(x=370, y=130, width=250)

        # Row 2
        contact = Label(frame, text="Contact No:", 
                        font=("Segoe UI", 15, "bold"), fg="#00B4D8", bg="#0f1724")
        contact.place(x=50, y=170)

        self.txt_contact = ttk.Entry(frame, textvariable=self.var_contact,
                                     font=("Segoe UI",15,"bold"))
        self.txt_contact.place(x=50, y=200, width=250)

        email = Label(frame, text="Email:", font=("Segoe UI", 15, "bold"),
                      fg="#00B4D8", bg="#0f1724")
        email.place(x=370, y=170)

        self.txt_email = ttk.Entry(frame, textvariable=self.var_email,
                                   font=("Segoe UI",15,"bold"))
        self.txt_email.place(x=370, y=200, width=250)

        # Row 3
        security_Question = Label(frame, text="Security Questions :", 
                                  font=("Segoe UI", 15, "bold"), 
                                  bg="#0f1724", fg="#00B4D8")
        security_Question.place(x=50, y=240)

        self.combo_security_Question = ttk.Combobox(frame, textvariable=self.var_securityQuestion,
                                                    font=("Segoe UI", 15, "bold"), state="readonly")
        self.combo_security_Question["values"] = ("Select", "Your Birth Place", "Your Girlfriend name", "Your Pet Name")
        self.combo_security_Question.place(x=50, y=270, width=250)
        self.combo_security_Question.current(0)

        security_Answer = Label(frame, text="Security Answer :", 
                                font=("Segoe UI", 15, "bold"), 
                                bg="#0f1724", fg="#00B4D8")
        security_Answer.place(x=370, y=240)

        self.txt_security = ttk.Entry(frame, textvariable=self.var_securityAnswer,
                                      font=("Segoe UI", 15))
        self.txt_security.place(x=370, y=270, width=250)

        # Row 4
        password = Label(frame, text="Password", font=("Segoe UI", 15, "bold"),
                         bg="#0f1724", fg="#00B4D8")
        password.place(x=50, y=310)

        self.txt_password = ttk.Entry(frame, textvariable=self.var_password, 
                                      font=("Segoe UI", 15), show="*")
        self.txt_password.place(x=50, y=340, width=250)

        confirm_password = Label(frame, text="Confirm Password", 
                                 font=("Segoe UI", 15, "bold"), 
                                 bg="#0f1724", fg="#00B4D8")
        confirm_password.place(x=370, y=310)

        self.txt_confirm_password = ttk.Entry(frame, textvariable=self.var_confirmpassword,
                                              font=("Segoe UI", 15), show="*")
        self.txt_confirm_password.place(x=370, y=340, width=250)

        #============Checkbutton=========
        self.var_checkbutton = IntVar()
        checkbutton = Checkbutton(frame, text="I Agree The Terms & Conditions",
                                  variable=self.var_checkbutton,
                                  bg="#0f1724", fg="#00B4D8", 
                                  font=("Segoe UI", 12, "bold"), 
                                  onvalue=1, offvalue=0)
        checkbutton.place(x=50, y=380)

        # ===========================buttons===========================
        img = Image.open(r"./pic/registerpbtn.png")
        img = img.resize((200, 50), Image.Resampling.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)
        b1 = Button(frame, image=self.photoimage, borderwidth=0,activebackground="#0f1724", cursor="hand2",bg="#0f1724",
                    command=self.register_data)
        b1.place(x=40, y=420, width=200,height=100)

        img1 = Image.open(r"./pic/loginbtn.png")
        img1 = img1.resize((200, 50), Image.Resampling.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        b2 = Button(frame, image=self.photoimage1, borderwidth=0,activebackground="#0f1724", cursor="hand2",bg="#0f1724",
                    command=self.return_login)
        b2.place(x=330, y=380, width=200,height=180)

        # # Register Button
        # img = Image.open(r"./pic/registerbtn.png")   # updated image path
        # img = img.resize((200, 60), Image.Resampling.LANCZOS)
        # self.photoimage = ImageTk.PhotoImage(img)
        # b1 = Button(frame, image=self.photoimage, borderwidth=0, cursor="hand2",
        #             bg="#0f1724", activebackground="#0f1724",
        #             command=self.register_data)
        # b1.place(x=50, y=320, width=200, height=60)

        # # Login Button
        # img1 = Image.open(r"./pic/loginbtn.png")
        # img1 = img1.resize((200, 60), Image.Resampling.LANCZOS)
        # self.photoimage1 = ImageTk.PhotoImage(img1)
        # b2 = Button(frame, image=self.photoimage1, borderwidth=0, cursor="hand2",
        #             bg="#0f1724", activebackground="#0f1724",
        #             command=self.root.quit)
        # b2.place(x=270, y=320, width=200, height=60)


    #========Function Declaration==========
    def register_data(self):
     if self.var_firstname.get() == "" or self.var_email.get() == "" or self.var_securityQuestion.get() == "Select":
        messagebox.showerror("Error", "All fields are required")
     elif self.var_password.get() != self.var_confirmpassword.get():
        messagebox.showerror("Error", "Password & Confirm Password must be same")
     elif self.var_checkbutton.get() == 0:
        messagebox.showerror("Error", "Please agree to our terms and conditions")
     else:
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="harshvardhan",
                database="projectdatabase"
            )
            my_cursor = conn.cursor()
            query = "select * from register where email=%s"
            value = (self.var_email.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()

            if row != None:
                messagebox.showerror("Error", "User already exists ! , please try another email ")
            else:
                my_cursor.execute(
                    "insert into register (firstname, lastname, contact, email, securityQ, securityA, password) values (%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_firstname.get(),
                        self.var_lastname.get(),
                        self.var_contact.get(),
                        self.var_email.get(),
                        self.var_securityQuestion.get(),
                        self.var_securityAnswer.get(),
                        self.var_password.get()
                    )
                )
                conn.commit()
                messagebox.showinfo("Success", f"You have Registered Successfully !\nWelcome {self.var_firstname.get()}!")

            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}")


    def return_login(self):
        self.root.destroy()



######################################################### Face_Recognition_System MAIN WINDOW  #######################################################################################

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)
        self.root.title("Face Recognition System")
        self.root.configure(bg="#121212")


        # Disable maximize and minimize (Windows only)
        if sys.platform.startswith("win32"):
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            style = ctypes.windll.user32.GetWindowLongPtrW(hwnd, -16)
            style &= ~0x00010000  # WS_MAXIMIZEBOX
            style &= ~0x00020000  # WS_MINIMIZEBOX
            ctypes.windll.user32.SetWindowLongPtrW(hwnd, -16, style)
            ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0027)

        # ---------------- Sidebar ----------------
        sidebar = Frame(self.root, bg="#0f1724")
        sidebar.place(x=0, y=0, width=200, height=720)

        # Logo / Title styled as logo
        try:
            logo_img = Image.open(r"./pic/logo.png").resize((140, 40), Image.Resampling.LANCZOS)
            self.logo = ImageTk.PhotoImage(logo_img)
            Label(sidebar, image=self.logo, bg="#0f1724").place(x=30, y=15)
        except Exception:
            Label(sidebar, text="FACE CMS", font=("Segoe UI", 14, "bold"),
                  bg="#0f1724", fg="#00B4D8").place(x=36, y=18)

        # Load icons for all buttons
        self.icons = {}
        icon_files = {
            "dashboard": "./pic/dashboard.png",
            "students": "./pic/students.png",
            "attendance": "./pic/attendance.png",
            "train": "./pic/train.png",
            "reports": "./pic/reports.png",
            "detector": "./pic/detector.png",
            "support": "./pic/supportdesk.png",
            "photos": "./pic/photos.png",
            "developer": "./pic/developer.png",
            "exit": "./pic/exit.png",
        }
        for name, path in icon_files.items():
            try:
                img = Image.open(path).resize((22, 22), Image.Resampling.LANCZOS)
            except Exception:
                img = Image.new("RGBA", (22, 22), (0, 0, 0, 0))
            self.icons[name] = ImageTk.PhotoImage(img)

        # Sidebar buttons (Logout removed, Exit kept)
        nav_buttons = [
            ("Dashboard", self.dummy, self.icons["dashboard"]),
            ("Student System", self.student_page, self.icons["students"]),
            ("Attendance", self.attendance_page, self.icons["attendance"]),
            ("Train Face", self.train_page, self.icons["train"]),
            ("Reports", self.dummy, self.icons["reports"]),
            ("Face Detector", self.face_recognition_page, self.icons["detector"]),
            ("Support Desk", self.dummy, self.icons["support"]),
            ("Photos", self.open_img, self.icons["photos"]),
            ("Developer", self.dummy, self.icons["developer"]),
            ("Exit", self.root.quit, self.icons["exit"]),
        ]

        # Place sidebar buttons with Exit in red
        y_pos = 80
        for text, cmd, icon in nav_buttons:
            fg_color = "white"
            active_fg = "white"
            if text == "Exit":  # make Exit button red
                fg_color = "#FF4C4C"
                active_fg = "#FF4C4C"

            btn = Button(sidebar, text=f"   {text}", image=icon, compound=LEFT,
                         font=("Segoe UI", 10, "bold"), bg="#0f1724", fg=fg_color,
                         activebackground="#0b2546", activeforeground=active_fg,
                         bd=0, relief=FLAT, anchor="w", command=cmd)
            btn.place(x=10, y=y_pos, width=180, height=40)
            y_pos += 48

        # ---------------- Main container ----------------
        container = Frame(self.root, bg="#121212")
        container.place(x=200, y=0, width=1080, height=720)

        main_frame = Frame(container, bg="#121212")
        main_frame.pack(fill=BOTH, expand=1)

        my_canvas = Canvas(main_frame, bg="#121212", highlightthickness=0)
        my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

        my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
        my_scrollbar.pack(side=RIGHT, fill=Y)

        my_canvas.configure(yscrollcommand=my_scrollbar.set)
        my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))

        content_frame = Frame(my_canvas, bg="#121212")
        my_canvas.create_window((0, 0), window=content_frame, anchor="nw")
        content_frame.config(width=1080, height=800)

        # Enable mouse scroll
        def _on_mousewheel(event):
            if event.num == 5 or event.delta == -120:
                my_canvas.yview_scroll(1, "units")
            elif event.num == 4 or event.delta == 120:
                my_canvas.yview_scroll(-1, "units")
        my_canvas.bind_all("<MouseWheel>", _on_mousewheel)
        my_canvas.bind_all("<Button-4>", _on_mousewheel)
        my_canvas.bind_all("<Button-5>", _on_mousewheel)

        # Top banners
        try:
            img = Image.open(r"./pic/multpeople1.jpg").resize((360, 130), Image.Resampling.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(img)
            Label(content_frame, image=self.photoimg, bg="#121212").place(x=0, y=0, width=360, height=130)
        except: pass

        try:
            img1 = Image.open(r"./pic/multpeople2.jpg").resize((360, 130), Image.Resampling.LANCZOS)
            self.photoimg1 = ImageTk.PhotoImage(img1)
            Label(content_frame, image=self.photoimg1, bg="#121212").place(x=360, y=0, width=360, height=130)
        except: pass

        try:
            img2 = Image.open(r"./pic/multpeople3.jpg").resize((360, 130), Image.Resampling.LANCZOS)
            self.photoimg2 = ImageTk.PhotoImage(img2)
            Label(content_frame, image=self.photoimg2, bg="#121212").place(x=720, y=0, width=360, height=130)
        except: pass

        # Title label
        Label(content_frame,
              text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
              font=("Segoe UI", 18, "bold"),
              bg="#1E1E2F", fg="#00B4D8").place(x=0, y=130, width=1080, height=55)

        # BG main image
        try:
            img3 = Image.open(r"./pic/main-left-removebg-preview-removebg-preview.png").resize((1070, 571), Image.Resampling.LANCZOS)
            self.photoimg3 = ImageTk.PhotoImage(img3)
            Label(content_frame, image=self.photoimg3, bg="#1E1E2F").place(x=5, y=190, width=1070, height=571)
        except: pass

        # Footer credit
        credit_lbl = Label(content_frame,
                           text="Made with ❤ and excellence by ",
                           font=("Segoe UI", 9, "italic"),
                           bg="#121212", fg="#cccccc")
        credit_lbl.place(x=700, y=770)

        credit_team = Label(content_frame,
                            text="Klubkonnect Team",
                            font=("Segoe UI", 9, "italic", "bold"),
                            bg="#121212", fg="#00B4D8")
        credit_team.place(x=905, y=770)

    # ---------------- Page Functions ----------------
    def student_page(self):
        self.new_window = Toplevel(self.root)
        self.app = student(self.new_window)

    def train_page(self):
        self.train_window = Toplevel(self.root)
        self.app = Train(self.train_window)

    def open_img(self):
        os.startfile("data")

    def face_recognition_page(self):
        self.recog_window = Toplevel(self.root)
        self.app = Face_Recognition(self.recog_window)
    
    def attendance_page(self):
        self.attendance_window = Toplevel(self.root)
        self.app =Attendance(self.attendance_window)

    def dummy(self):
        try:
            from tkinter import messagebox
            messagebox.showinfo("Info", "This feature is under development.")
        except: pass



if __name__ == '__main__':
    main()
