from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import ctypes # for no maximize and minimize
import sys # for no maximize and minimize
import mysql.connector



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
                    command=self.root.quit)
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

if __name__ == "__main__":
    root = Tk()
    app = Register(root)
    root.mainloop()