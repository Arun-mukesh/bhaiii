# DATE :11/09/2025
# AUTHOR : HARSH 
# PLAYLISTVIDEO: 05 COMPLETED


from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from studentpage import  student
import ctypes # for no maximize and minimize
import sys # for no maximize and minimize
import os
from tkinter import messagebox
import numpy as np
import cv2



# import mysql.connctor

class Train:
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
        content_frame = Frame(my_canvas, bg="#1E1E2F")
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

 # Title label
      
       

         # Title label
        title_lbl= Label(content_frame,
              text="TRAIN DATA SET",
              font=("Segoe UI", 24, "bold"),
              bg="#1E1E2F", fg="#00B4D8").place(x=0, y=0, width=1280, height=55)



        img_top = Image.open(r"./pic/multpeople1.jpg").resize((427, 130), Image.Resampling.NEAREST)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1280, height=130)

    # button for train
        b1_title = Button(self.root, text="TRAIN DATA SET", command=self.train_classifier ,cursor="hand2", font=("tahoma", 12, "bold"), bg="#0f1724", fg="#00B4D8")
        b1_title.place(x=400, y=190, width=500, height=50)

    # button for train


        img_bottom = Image.open(r"./pic/multpeople1.jpg").resize((427, 130), Image.Resampling.NEAREST)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl = Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=0, y=250, width=1280, height=130)


    # function for train
    def train_classifier(self):
     data_dir = "data"
     if not os.path.exists(data_dir):
        messagebox.showerror("Error", f"Dataset folder '{data_dir}' not found!")
        return

     path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

     faces = []
     ids = []
     for image in path:
        try:
            img = Image.open(image).convert('L')  # grayscale
            imageNp = np.array(img, 'uint8')

            # filename format: name.id.sample.jpg
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)

        except Exception as e:
            print(f"Skipping file {image}: {e}")
            continue

     if len(faces) == 0 or len(ids) == 0:
        messagebox.showerror("Error", "No valid training images found in 'data' folder!")
        return

     ids = np.array(ids)

    # Train classifier
     clf = cv2.face.LBPHFaceRecognizer_create()
     clf.train(faces, ids)
     clf.write("classifier.xml")
     cv2.destroyAllWindows()
     messagebox.showinfo("Result", "Training datasets completed successfully!")
























if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()