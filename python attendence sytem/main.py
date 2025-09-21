# DATE :07/09/2025
# AUTHOR : HARSH 
# PLAYLISTVIDEO: 01 COMPLETED

from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from studentpage import student
import ctypes
import sys
import os
from train import Train
import cv2
from face_recognition import Face_Recognition
from attendance import Attendance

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
        self.app = Attendance(self.attendance_window)

    def dummy(self):
        try:
            from tkinter import messagebox
            messagebox.showinfo("Info", "This feature is under development.")
        except: pass

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()


# Inside your main window
content_frame = Frame(root, bg="#121212")
content_frame.place(x=220, y=0, width=1080, height=720)  # Adjust according to your sidebar

def open_student_page():
    for widget in content_frame.winfo_children():
        widget.destroy()
    StudentPage(content_frame)   