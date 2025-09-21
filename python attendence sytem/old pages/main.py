# DATE :07/09/2025
# AUTHOR : HARSH 
# PLAYLISTVIDEO: 01 COMPLETED


from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from studentpage import student
import ctypes # for no maximize and minimize
import sys # for no maximize and minimize
import os
from train import Train
from login import Login_Window
import cv2

# import mysql.connctor

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)  # Disable resizing (no maximize or resize)

        self.root.title("Face Recognition System")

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

        # Main frame for scrollbar
        main_frame = Frame(self.root)
        main_frame.pack(fill=BOTH, expand=1)

        # Canvas for scrolling
        my_canvas = Canvas(main_frame, bg="black")
        my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

        # Scrollbar
        my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
        my_scrollbar.pack(side=RIGHT, fill=Y)

        my_canvas.configure(yscrollcommand=my_scrollbar.set)
        my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))

        # Content frame inside canvas
        content_frame = Frame(my_canvas, bg="black")
        my_canvas.create_window((0, 0), window=content_frame, anchor="nw")

        # !!! This is the key line to make scrolling work with .place() !!!
        content_frame.config(width=1280, height=800)  # Set height > 720



    # Enable mouse wheel scrolling (cross-platform)
        def _on_mousewheel(event):
            if event.num == 5 or event.delta == -120:
                my_canvas.yview_scroll(1, "units")
            elif event.num == 4 or event.delta == 120:
                my_canvas.yview_scroll(-1, "units")
        my_canvas.bind_all("<MouseWheel>", _on_mousewheel)      # Windows and Mac
        my_canvas.bind_all("<Button-4>", _on_mousewheel)        # Linux scroll up
        my_canvas.bind_all("<Button-5>", _on_mousewheel)        # Linux scroll down




        # Top images
        img = Image.open(r"./pic/multpeople1.jpg").resize((427, 130), Image.Resampling.NEAREST)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(content_frame, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=427, height=130)

        img1 = Image.open(r"./pic/multpeople2.jpg").resize((427, 130), Image.Resampling.NEAREST)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl1 = Label(content_frame, image=self.photoimg1, bg="black")
        f_lbl1.place(x=427, y=0, width=427, height=130)

        img2 = Image.open(r"./pic/multpeople3.jpg").resize((427, 130), Image.Resampling.NEAREST)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl2 = Label(content_frame, image=self.photoimg2)
        f_lbl2.place(x=852, y=0, width=427, height=130)

        

        # Title label
        title_lbl = Label(
            content_frame,
            text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
            font=("SAIBA-45", 24, "bold"),
            bg="#0f1724",
            fg="#00B4D8",
            # anchor="w",
            # justify="left"
        )
        title_lbl.place(x=0, y=130, width=1280, height=55)

        main_frame1 = Frame(content_frame, bd=2, bg="#0f1724")  # Place on content_frame, NOT bg_img
        main_frame1.place(x=5, y=190, width=1250, height=600)

# BG image (optional, can be commented out if not needed)
        img3 = Image.open(r"./pic/main-left-removebg-preview-removebg-preview.png").resize((1280, 710), Image.Resampling.NEAREST)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(content_frame, image=self.photoimg3)
        bg_img.place(x=630, y=191, width=610, height=571)
        # bg_img = Label(content_frame,bg="#0f1724")
        # bg_img.place(x=640, y=250, width=610, height=410)
        # self.gif_bg_frames = [PhotoImage(file="./pic/main-lright.png", format=f"gif -index {i}") for i in range(40)]
        
        # def update_gif_bg(ind):
        #     frame = self.gif_bg_frames[ind]
        #     ind = (ind + 1) % len(self.gif_bg_frames)
        #     bg_img.configure(image=frame)
        #     self.root.after(100, update_gif_bg, ind)
        # update_gif_bg(0)


#  ############################################################  700 left container width ############################
        # Left side frame 
        Left_frame = LabelFrame(main_frame1, bd=2, relief=RIDGE, text="Student Details", font=("SAIBA-45", 12, "bold"))
        Left_frame.place(x=10, y=0, width=610, height=570) # left side container width 
#  ############################################################  700 left container width ############################

        # Student Button
        img4 = Image.open(r"./pic/detail.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        b1 = Button(Left_frame, image=self.photoimg4, command=self.student_page, cursor="hand2")
        b1.place(x=20, y=28, width=100, height=100)
        b1_title = Button(Left_frame, text="Student Details", command=self.student_page ,cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b1_title.place(x=20, y=110, width=100, height=30)

        # Detect-face Button
        img5 = Image.open(r"./pic/detector.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        b2 = Button(Left_frame, image=self.photoimg5, cursor="hand2")
        b2.place(x=180, y=28, width=100, height=100)
        b2_title = Button(Left_frame, text="Face Detector", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b2_title.place(x=180, y=110, width=100, height=30)

        # Attendance Button
        img6 = Image.open(r"./pic/attendance.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        b3 = Button(Left_frame, image=self.photoimg6, cursor="hand2")
        b3.place(x=340, y=28, width=100, height=100)
        b3_title = Button(Left_frame, text="Attendance", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b3_title.place(x=340, y=110, width=100, height=30)

        # Support Desk Button
        img7 = Image.open(r"./pic/supportdesk.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg7 = ImageTk.PhotoImage(img7)
        b4 = Button(Left_frame, image=self.photoimg7, cursor="hand2")
        b4.place(x=20, y=175, width=100, height=100)
        b4_title = Button(Left_frame, text="Support Desk", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b4_title.place(x=20, y=260, width=100, height=30)

        # Train Face Button
        img8 = Image.open(r"./pic/trainface.jpg").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg8 = ImageTk.PhotoImage(img8)
        b5 = Button(Left_frame, image=self.photoimg8, command=self.train_page, cursor="hand2")
        b5.place(x=180, y=175, width=100, height=100)
        b5_title = Button(Left_frame, text="Train Face", command=self.train_page, cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b5_title.place(x=180, y=260, width=100, height=30)

        # Photos Button
        img9 = Image.open(r"./pic/photos.jpg").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg9 = ImageTk.PhotoImage(img9)
        b6 = Button(Left_frame, image=self.photoimg9, command=self.open_img,  cursor="hand2")
        b6.place(x=340, y=175, width=100, height=100)
        b6_title = Button(Left_frame, text="Photos", command=self.open_img, cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b6_title.place(x=340, y=260, width=100, height=30)

        # Developer Button
        img10 = Image.open(r"./pic/developer.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg10 = ImageTk.PhotoImage(img10)
        b7 = Button(Left_frame, image=self.photoimg10, cursor="hand2")
        b7.place(x=20, y=330, width=100, height=100)
        b7_title = Button(Left_frame, text="Developer", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b7_title.place(x=20, y=415, width=100, height=30)

        # Exit Button
        img11 = Image.open(r"./pic/exit.png").resize((100, 100), Image.Resampling.NEAREST)
        self.photoimg11 = ImageTk.PhotoImage(img11)
        b8 = Button(Left_frame, image=self.photoimg11, cursor="hand2")
        b8.place(x=180, y=330, width=100, height=100)
        b8_title = Button(Left_frame, text="Exit", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b8_title.place(x=180, y=415, width=100, height=30)

    # calling student page function 

    def student_page(self):
        self.new_window =Toplevel(self.root)
        self.app = student(self.new_window)

    # calling train function
    def train_page(self):
        self.train_window =Toplevel(self.root)
        self.app = Train(self.train_window)

    #calling photos function
    def open_img(self):
        os.startfile("data")

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()


    



    # =============================================================ENDING PLAYLIST VIDEO 01 =================================================================


#  +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

