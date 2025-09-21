# train.py

# DATE :11/09/2025
# AUTHOR : HARSH 
# PLAYLISTVIDEO: 05 COMPLETED

from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import ctypes, sys, os
import numpy as np
import cv2

class Train:
    def __init__(self, root, main_root=None):
        self.root = root
        self.main_root = main_root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)
        self.root.title("FACE CMS - Train Module")

        # ---------------- Disable maximize/minimize ----------------
        if sys.platform.startswith("win32"):
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            style = ctypes.windll.user32.GetWindowLongPtrW(hwnd, -16)
            style &= ~0x00010000  # WS_MAXIMIZEBOX
            style &= ~0x00020000  # WS_MINIMIZEBOX
            ctypes.windll.user32.SetWindowLongPtrW(hwnd, -16, style)
            ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0027)

        # ---------------- Left Sidebar ----------------
        sidebar = Frame(self.root, bg="#0f1724")
        sidebar.place(x=0, y=0, width=200, height=720)

        # FACE CMS Title
        Label(sidebar, text="FACE CMS", font=("Segoe UI", 16, "bold"),
              bg="#0f1724", fg="#00B4D8").place(x=20, y=20)

        # Bottom buttons (Go Back + Exit) → shifted 5–8px above bottom
        back_btn = Button(sidebar, text="⬅ Go Back", font=("Segoe UI", 11, "bold"),
                          bg="#1E1E2F", fg="#00B4D8", bd=0,
                          activebackground="#121212", activeforeground="#00B4D8",
                          command=self.go_back)
        back_btn.place(x=20, y=720-100, width=160, height=35)  # now 640 → 640 px from top

        exit_btn = Button(sidebar, text="❌ Exit", font=("Segoe UI", 11, "bold"),
                          bg="#1E1E2F", fg="#FF4C4C", bd=0,
                          activebackground="#121212", activeforeground="#FF4C4C",
                          command=self.root.quit)
        exit_btn.place(x=20, y=720-60, width=160, height=35)  # now 680 → 680 px from top

        # ---------------- Main Content ----------------
        container = Frame(self.root, bg="#1B1818")
        container.place(x=200, y=0, width=1080, height=720)

        # ---------------- Page Title ----------------
        Label(container,
              text="TRAIN DATASET",
              font=("Segoe UI", 22, "bold"),
              bg="#1E1E2F", fg="#00B4D8").pack(fill=X, pady=(5, 10))

        # ---------------- Training Section Frame ----------------
        training_frame = Frame(container, bg="#1E1E2F")
        training_frame.pack(fill=BOTH, expand=True, pady=(20, 0))

        inner_frame = Frame(training_frame, bg="#1E1E2F")
        inner_frame.place(relx=0.5, rely=0.4, anchor=CENTER)

        # Banner Image inside training inner frame
        try:
            img_top = Image.open(r"./pic/multpeople1.jpg").resize((800, 150), Image.Resampling.LANCZOS)
            self.photoimg_top = ImageTk.PhotoImage(img_top)
            Label(inner_frame, image=self.photoimg_top, bg="#1E1E2F").pack(pady=10)
        except:
            pass

        # Training Button inside training inner frame
        train_btn = Button(inner_frame, text="▶ START TRAINING", command=self.train_classifier,
                           cursor="hand2", font=("tahoma", 14, "bold"),
                           bg="#00B4D8", fg="white", activebackground="#0090a3", relief=FLAT)
        train_btn.pack(pady=20, ipadx=40, ipady=10)

        # ---------------- Fixed Footer ----------------
        footer = Frame(container, bg="#121212")
        footer.pack(side=BOTTOM, fill=X)

        credit_team = Label(footer,
                            text="Klubkonnect Team",
                            font=("Segoe UI", 9, "italic", "bold"),
                            bg="#121212", fg="#00B4D8")
        credit_team.pack(side=RIGHT,padx=10, pady=5)


        credit_lbl = Label(footer,
                           text="Made with ❤ and excellence by ",
                           font=("Segoe UI", 9, "italic"),
                           bg="#121212", fg="#888888")
        credit_lbl.pack(side=RIGHT,padx=10, pady=5)

      
    # ---------------- Go Back ----------------
    def go_back(self):
        self.root.destroy()
        if self.main_root:
            from main import Face_Recognition_System
            Face_Recognition_System(self.main_root)

    # ---------------- Training Function ----------------
    def train_classifier(self):
        data_dir = "data"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Dataset folder '{data_dir}' not found!")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
        faces, ids = [], []

        for image in path:
            try:
                img = Image.open(image).convert('L')  # grayscale
                imageNp = np.array(img, 'uint8')
                id = int(os.path.split(image)[1].split('.')[1])  # name.id.sample.jpg
                faces.append(imageNp)
                ids.append(id)
            except Exception as e:
                print(f"Skipping file {image}: {e}")
                continue

        if len(faces) == 0 or len(ids) == 0:
            messagebox.showerror("Error", "No valid training images found in 'data' folder!")
            return

        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed successfully!")

if __name__ == "__main__":
    root = Tk()
    app = Train(root)
    root.mainloop()
