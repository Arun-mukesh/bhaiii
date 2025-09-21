from tkinter import *
from tkinter import ttk

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.title("Face Recognition System")

        # Main frame for scrollbar
        main_frame = Frame(self.root)
        main_frame.pack(fill=BOTH, expand=1)

        # Canvas for scrolling
        my_canvas = Canvas(main_frame, bg="#0f1724")
        my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

        # Scrollbar
        my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
        my_scrollbar.pack(side=RIGHT, fill=Y)

        my_canvas.configure(yscrollcommand=my_scrollbar.set)
        my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))

        # Content frame inside canvas
        content_frame = Frame(my_canvas, bg="#0f1724")
        my_canvas.create_window((0, 0), window=content_frame, anchor="nw")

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

        # --- Animated GIFs for all images ---
        # Top images
        self.gif1_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]  # replace 10 with frame count
        f_lbl = Label(content_frame)
        f_lbl.place(x=0, y=0, width=427, height=130)
        def update_gif1(ind):
            frame = self.gif1_frames[ind]
            ind = (ind + 1) % len(self.gif1_frames)
            f_lbl.configure(image=frame)
            self.root.after(100, update_gif1, ind)
        update_gif1(0)

        self.gif2_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        f_lbl1 = Label(content_frame)
        f_lbl1.place(x=427, y=0, width=427, height=130)
        def update_gif2(ind):
            frame = self.gif2_frames[ind]
            ind = (ind + 1) % len(self.gif2_frames)
            f_lbl1.configure(image=frame)
            self.root.after(100, update_gif2, ind)
        update_gif2(0)

        self.gif3_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        f_lbl2 = Label(content_frame)
        f_lbl2.place(x=852, y=0, width=427, height=130)
        def update_gif3(ind):
            frame = self.gif3_frames[ind]
            ind = (ind + 1) % len(self.gif3_frames)
            f_lbl2.configure(image=frame)
            self.root.after(100, update_gif3, ind)
        update_gif3(0)

        self.gif_bg_frames = [PhotoImage(file="main.gif", format=f"gif -index {i}") for i in range(10)]
        bg_img = Label(content_frame)
        bg_img.place(x=0, y=130, width=1280, height=710)
        def update_gif_bg(ind):
            frame = self.gif_bg_frames[ind]
            ind = (ind + 1) % len(self.gif_bg_frames)
            bg_img.configure(image=frame)
            self.root.after(100, update_gif_bg, ind)
        update_gif_bg(0)

        # Title label
        title_lbl = Label(
            content_frame,
            text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
            font=("SAIBA-45", 18, "bold"),
            bg="black",
            fg="#00B4D8",
            anchor="w",
            justify="left"
        )
        title_lbl.place(x=0, y=130, width=1280, height=35)

        # Student Button
        self.gif4_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b1 = Button(content_frame, cursor="hand2")
        b1.place(x=20, y=28, width=100, height=100)
        def update_gif4(ind):
            frame = self.gif4_frames[ind]
            ind = (ind + 1) % len(self.gif4_frames)
            b1.configure(image=frame)
            self.root.after(100, update_gif4, ind)
        update_gif4(0)
        b1_title = Button(content_frame, text="Student Details", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b1_title.place(x=20, y=110, width=100, height=30)

        # Detect-face Button
        self.gif5_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b2 = Button(content_frame, cursor="hand2")
        b2.place(x=180, y=28, width=100, height=100)
        def update_gif5(ind):
            frame = self.gif5_frames[ind]
            ind = (ind + 1) % len(self.gif5_frames)
            b2.configure(image=frame)
            self.root.after(100, update_gif5, ind)
        update_gif5(0)
        b2_title = Button(content_frame, text="Face Detector", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b2_title.place(x=180, y=110, width=100, height=30)

        # Attendance Button
        self.gif6_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b3 = Button(content_frame, cursor="hand2")
        b3.place(x=340, y=28, width=100, height=100)
        def update_gif6(ind):
            frame = self.gif6_frames[ind]
            ind = (ind + 1) % len(self.gif6_frames)
            b3.configure(image=frame)
            self.root.after(100, update_gif6, ind)
        update_gif6(0)
        b3_title = Button(content_frame, text="Attendance", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b3_title.place(x=340, y=110, width=100, height=30)

        # Support Desk Button
        self.gif7_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b4 = Button(content_frame, cursor="hand2")
        b4.place(x=20, y=175, width=100, height=100)
        def update_gif7(ind):
            frame = self.gif7_frames[ind]
            ind = (ind + 1) % len(self.gif7_frames)
            b4.configure(image=frame)
            self.root.after(100, update_gif7, ind)
        update_gif7(0)
        b4_title = Button(content_frame, text="Support Desk", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b4_title.place(x=20, y=260, width=100, height=30)

        # Train Face Button
        self.gif8_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b5 = Button(content_frame, cursor="hand2")
        b5.place(x=180, y=175, width=100, height=100)
        def update_gif8(ind):
            frame = self.gif8_frames[ind]
            ind = (ind + 1) % len(self.gif8_frames)
            b5.configure(image=frame)
            self.root.after(100, update_gif8, ind)
        update_gif8(0)
        b5_title = Button(content_frame, text="Train Face", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b5_title.place(x=180, y=260, width=100, height=30)

        # Photos Button
        self.gif9_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b6 = Button(content_frame, cursor="hand2")
        b6.place(x=340, y=175, width=100, height=100)
        def update_gif9(ind):
            frame = self.gif9_frames[ind]
            ind = (ind + 1) % len(self.gif9_frames)
            b6.configure(image=frame)
            self.root.after(100, update_gif9, ind)
        update_gif9(0)
        b6_title = Button(content_frame, text="Photos", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b6_title.place(x=340, y=260, width=100, height=30)

        # Developer Button
        self.gif10_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b7 = Button(content_frame, cursor="hand2")
        b7.place(x=20, y=480, width=100, height=100)
        def update_gif10(ind):
            frame = self.gif10_frames[ind]
            ind = (ind + 1) % len(self.gif10_frames)
            b7.configure(image=frame)
            self.root.after(100, update_gif10, ind)
        update_gif10(0)
        b7_title = Button(content_frame, text="Developer", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b7_title.place(x=20, y=580, width=100, height=30)

        # Exit Button
        self.gif11_frames = [PhotoImage(file="bgmain.gif", format=f"gif -index {i}") for i in range(10)]
        b8 = Button(content_frame, cursor="hand2")
        b8.place(x=180, y=480, width=100, height=100)
        def update_gif11(ind):
            frame = self.gif11_frames[ind]
            ind = (ind + 1) % len(self.gif11_frames)
            b8.configure(image=frame)
            self.root.after(100, update_gif11, ind)
        update_gif11(0)
        b8_title = Button(content_frame, text="Exit", cursor="hand2", font=("tahoma", 8, "bold"), bg="#0f1724", fg="#00B4D8")
        b8_title.place(x=180, y=580, width=100, height=30)

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()