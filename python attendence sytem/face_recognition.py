# face_recognition.py
# DATE :13/09/2025
# AUTHOR : ARUN 
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from studentpage import student  # keep if you need it
import mysql.connector  # SQL connector
import ctypes  # for no maximize and minimize
import sys  # for no maximize and minimize
import os
from tkinter import messagebox
from time import strftime
from datetime import datetime
import numpy as np
import cv2
import threading


# If you want the camera to start automatically when app opens, set to True
AUTO_START = False

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)
        self.root.title("Face Recognition System")



        

        # Title label
        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("Segoe UI", 24, "bold"), bg="#0f1724", fg="#00B4D8")
        title_lbl.place(x=0, y=0, width=1280, height=55)

       

        # base path of this script
        self.base_path = os.path.dirname(os.path.abspath(__file__))

        # Left image (try/catch if image missing)
        left_img_path = os.path.join(self.base_path, "pic", "mainleft.png")
        try:
            img_left = Image.open(left_img_path).resize((1280, 720), Image.Resampling.NEAREST)
            self.photoimg_left = ImageTk.PhotoImage(img_left)
            f_lbl_left = Label(self.root, image=self.photoimg_left,bg="#0f1724")
            f_lbl_left.place(x=0, y=55, width=1280, height=700)
        except Exception:
            # fallback: plain label
            f_lbl_left = Label(self.root, bg="#0f1724")
            f_lbl_left.place(x=0, y=55, width=1280, height=700)

        # Right image
        # right_img_path = os.path.join(self.base_path, "pic", "detector.png")
        # try:
        #     img_right = Image.open(right_img_path).resize((950, 700), Image.Resampling.NEAREST)
        #     self.photoimg_right = ImageTk.PhotoImage(img_right)
        #     f_lbl_right = Label(self.root, image=self.photoimg_right)
        #     f_lbl_right.place(x=650, y=55, width=950, height=700)
        # except Exception:
        #     f_lbl_right = Label(self.root, bg="black")
        #     f_lbl_right.place(x=650, y=55, width=950, height=700)

        # Start recognition button
        b1_title = Button(f_lbl_left, text="START FACE RECOGNITION", cursor="hand2",
                         font=("Segoe UI", 10, "bold"),        
                         bg="#00B4D8", fg="white",   # bright cyan
                         activebackground="#0096c7", activeforeground="white",
                         relief=FLAT,
                         command=self.start_recognition_thread)
        b1_title.place(x=480, y=500, width=300, height=40)

        # If you want camera to start immediately, run in thread
        if AUTO_START:
            self.start_recognition_thread()

    def start_recognition_thread(self):
        # run recognition in a new thread so the Tk GUI stays responsive
        t = threading.Thread(target=self.face_recog, daemon=True)
        t.start()


        # ======================================= mark attendance function ======================================
    # def mark_attendance(self, i, r, d, s):
    # # Build path relative to script
    #     path = os.path.join(self.base_path, "attendance_report", "attendance.csv")

    # # Ensure folder exists
    #     os.makedirs(os.path.dirname(path), exist_ok=True)

    #     # Ensure file exists (create header if new)
    #     if not os.path.exists(path):
    #         with open(path, "w", newline="\n") as f:
    #             f.write("StudentID,Roll,Name,Department,Time,Date,Status")

    #     # Now open in read+append mode
    #     with open(path, "r+", newline="\n") as f:
    #         myDataList = f.readlines()
    #         today = datetime.now().strftime("%d/%m/%Y")

    #         # Check if student already marked today
    #         already_marked = any(
    #             (line.split(",")[0] == s and line.split(",")[5] == today)
    #             for line in myDataList if line.strip()
    #         )

    #         if not already_marked:
    #             now = datetime.now()
    #             d1 = now.strftime("%d/%m/%Y")
    #             dtString = now.strftime("%H:%M:%S")
    #             f.write(f"\n{s},{r},{i},{d},{dtString},{d1},Present")
    #             messagebox.showinfo("Success", "Attendance Marked Successfully", parent=self.root)


    def mark_attendance(self, i, r,n,d):
        with open(r".\attendance_report\attendance.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split((","))
                name_list.append(entry[0])

            if ((i not in name_list) and (n not in name_list) and (r not in name_list) and (d not in name_list)):
                from datetime import datetime
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")
                messagebox.showinfo("Success", "Attendance Marked Successfully", parent=self.root)



    # ====================================== Face Recognition =====================================
    def face_recog(self):
        # nested helper: detect, draw and annotate
        def draw_boundary(img, classifier, scaleFactor, minNeighbors,text,color, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []
            for (x, y, w, h) in features:
                # draw rectangle (green by default)
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                # try:
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))
                connect = mysql.connector.connect(host="localhost", user="root", password="harshvardhan", database="projectdatabase")
                mycursor = connect.cursor()





# ========================================= new code =================================


                mycursor.execute("select Name from student where StudentID=%s", (id,))
                n = mycursor.fetchone()
                n = n[0] if n else "Unknown"

                mycursor.execute("select Roll from student where StudentID=%s", (id,))
                r = mycursor.fetchone()
                r = r[0] if r else "Unknown"

                mycursor.execute("select Department from student where StudentID=%s", (id,))
                d = mycursor.fetchone()
                d = d[0] if d else "Unknown"

                mycursor.execute("select StudentID from student where StudentID=%s", (id,))
                i = mycursor.fetchone()
                i = i[0] if i else "Unknown"

# ========================================= new code =================================




                # mycursor.execute("select Name from student where StudentID= "+str(id))

                # # mycursor.execute("select Name from student where StudentID= %s",str(id,) )
                # n = mycursor.fetchone()
                # # n = n[0] if n else "Unknown"
                # n = "+".join(n)

                # # i = row[0] if row else "Unknown"
                # mycursor.execute("select Roll from student where StudentID= "+str(id))

                # # mycursor.execute("select Roll from student where StudentID= %s", str(id,))
                # r = mycursor.fetchone()
                # # r = r[0] if r else "Unknown"
                # r = "+".join(r)


                # mycursor.execute("select Department from student where StudentID= "+str(id))

                # # mycursor.execute("select Department from student where StudentID= %s", str(id,)) 
                # d = mycursor.fetchone()
                # # d = d[0] if d else "Unknown"
                # d = "+".join(d)


                # mycursor.execute("select StudentID from student where StudentID= "+str(id))
                
                # # mycursor.execute("select StudentID from student where StudentID= %s", str(id,))
                # i = mycursor.fetchone()
                # i = "+".join(i)

                # # mycursor.execute("select StudentID from student where StudentID=%s", (id,))



                if confidence >77 :
                    cv2.putText(img, f"STUDENT ID: {i}", (x, y - 100), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Roll: {r}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"NAME: {n}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Department: {d}", (x, y - 25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    
                    if n!="Unknown" and r!="Unknown" and d!="Unknown" and i!="Unknown":
                        self.mark_attendance(i,r,n,d)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "UNKNOWN FACE", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

                coord = [x, y, w, y]
            return coord
                    # Fetch details from DB


        def recognize(img, clf, faceCascade):
             coord = draw_boundary(img, faceCascade, 1.1, 10, "Face", (255, 25, 255), clf)
             return img
            
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml") 
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")


        video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("    Welcome to Face Recognition", img)

            if cv2.waitKey(1) == 13:  # Enter key to break
                break

        video_cap.release()
        cv2.destroyAllWindows()


      


if __name__ == "__main__":
    root = Tk()
    app = Face_Recognition(root)
    root.mainloop()




# ########################################################################################### NEW CODE ###########################################################################################


# # face_recognition.py
# # DATE :13/09/2025
# # AUTHOR : ARUN

# from tkinter import *
# from tkinter import ttk, messagebox
# from PIL import Image, ImageTk
# from studentpage import student  # keep if you need it
# import mysql.connector
# import ctypes
# import sys
# import os
# from time import strftime
# from datetime import datetime
# import numpy as np
# import cv2
# import threading

# # If you want the camera to start automatically when app opens, set to True
# AUTO_START = False

# class Face_Recognition:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1280x720+0+0")
#         self.root.resizable(False, False)
#         self.root.title("Face Recognition System")

#         # Title label
#         title_lbl = Label(self.root, text="FACE RECOGNITION",
#                           font=("Segoe UI", 24, "bold"),
#                           bg="#0f1724", fg="#00B4D8")
#         title_lbl.place(x=0, y=0, width=1280, height=55)

#         # base path of this script
#         self.base_path = os.path.dirname(os.path.abspath(__file__))

#         # Left image (optional)
#         left_img_path = os.path.join(self.base_path, "pic", "mainleft.png")
#         try:
#             img_left = Image.open(left_img_path).resize((1280, 720), Image.Resampling.NEAREST)
#             self.photoimg_left = ImageTk.PhotoImage(img_left)
#             f_lbl_left = Label(self.root, image=self.photoimg_left, bg="#0f1724")
#             f_lbl_left.place(x=0, y=55, width=1280, height=700)
#         except Exception:
#             f_lbl_left = Label(self.root, bg="#0f1724")
#             f_lbl_left.place(x=0, y=55, width=1280, height=700)

#         # Start recognition button
#         b1_title = Button(f_lbl_left, text="START FACE RECOGNITION", cursor="hand2",
#                          font=("Segoe UI", 10, "bold"),
#                          bg="#00B4D8", fg="white",
#                          activebackground="#0096c7", activeforeground="white",
#                          relief=FLAT,
#                          command=self.start_recognition_thread)
#         b1_title.place(x=480, y=500, width=300, height=40)

#         if AUTO_START:
#             self.start_recognition_thread()

#     def start_recognition_thread(self):
#         t = threading.Thread(target=self.face_recog, daemon=True)
#         t.start()

#     def mark_attendance(self, i, r, d, n):
#         path = os.path.join(self.base_path, "attendance_report", "attendance.csv")
#         os.makedirs(os.path.dirname(path), exist_ok=True)

#         with open(path, "a+", newline="\n") as f:
#             f.seek(0)
#             myDataList = f.readlines()
#             name_list = [line.split(",")[0] for line in myDataList]

#             if ((n not in name_list) and (r not in name_list) and (d not in name_list)):
#                 now = datetime.now()
#                 d1 = now.strftime("%d/%m/%Y")
#                 dtString = now.strftime("%H:%M:%S")
#                 f.writelines(f"\n{n},{r},{i},{d},{dtString},{d1},Present")
#                 messagebox.showinfo("Success", "Attendance Marked Successfully", parent=self.root)

#     # ====================================== Face Recognition =====================================
#     def face_recog(self):
#         def draw_boundary(img, classifier, scaleFactor, minNeighbors, text, color, clf):
#             gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#             features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
#             coord = []
#             for (x, y, w, h) in features:
#                 cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
#                 id, predict = clf.predict(gray_image[y:y + h, x:x + w])
#                 confidence = int((100 * (1 - predict / 300)))

#                 connect = mysql.connector.connect(host="localhost", user="root", password="harshvardhan", database="projectdatabase")
#                 mycursor = connect.cursor()

#                 mycursor.execute("select Name from student where StudentID=%s", (str(id),))
#                 n = mycursor.fetchone()
#                 n = n[0] if n else "Unknown"

#                 mycursor.execute("select Roll from student where StudentID=%s", (str(id),))
#                 r = mycursor.fetchone()
#                 r = r[0] if r else "Unknown"

#                 mycursor.execute("select Department from student where StudentID=%s", (str(id),))
#                 d = mycursor.fetchone()
#                 d = d[0] if d else "Unknown"

#                 mycursor.execute("select StudentID from student where StudentID=%s", (str(id),))
#                 i = mycursor.fetchone()
#                 i = i[0] if i else "Unknown"

#                 if confidence > 30:
#                     cv2.putText(img, f"STUDENT ID: {i}", (x, y - 100), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"Roll: {r}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"NAME: {n}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"Department: {d}", (x, y - 25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     self.mark_attendance(i, r, d, n)
#                 else:
#                     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
#                     cv2.putText(img, "UNKNOWN FACE", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

#                 coord = [x, y, w, h]
#             return coord

#         def recognize(img, clf, faceCascade):
#             if img is None:
#                 return None
#             coord = draw_boundary(img, faceCascade, 1.1, 10, "Face", (255, 25, 255), clf)
#             return img

#         # Haar cascade with full path
#         faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
#         if faceCascade.empty():
#             messagebox.showerror("Error", "Could not load Haar Cascade file")
#             return

#         clf = cv2.face.LBPHFaceRecognizer_create()
#         if not os.path.exists("classifier.xml"):
#             messagebox.showerror("Error", "classifier.xml not found")
#             return
#         clf.read("classifier.xml")

#         url = "https://192.168.31.80:8080/video"   # replace with your phone’s URL
#         video_cap = cv2.VideoCapture(url)

#         # video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
#         if not video_cap.isOpened():
#             messagebox.showerror("Error", "Cannot access webcam")
#             return

#         while True:
#             ret, img = video_cap.read()
#             if not ret:
#                 print("Failed to grab frame")
#                 break
#             img = cv2.resize(img, (640, 480))

#             img = recognize(img, clf, faceCascade)
#             if img is None:
#                 continue

#             cv2.imshow("Welcome to Face Recognition", img)

#             if cv2.waitKey(1) == 13:  # Enter key
#                 break

#         video_cap.release()
#         cv2.destroyAllWindows()


# if __name__ == "__main__":
#     root = Tk()
#     app = Face_Recognition(root)
#     root.mainloop()




# ------------------------------------------------------------------ new code =======================================================================================

# from tkinter import *
# from tkinter import ttk, messagebox
# from PIL import Image, ImageTk
# import mysql.connector
# import os
# from datetime import datetime
# import cv2
# import threading

# AUTO_START = False

# class Face_Recognition:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1280x720+0+0")
#         self.root.resizable(False, False)
#         self.root.title("Face Recognition System")

#         # Title label
#         title_lbl = Label(self.root, text="FACE RECOGNITION",
#                           font=("Segoe UI", 24, "bold"),
#                           bg="#0f1724", fg="#00B4D8")
#         title_lbl.place(x=0, y=0, width=1280, height=55)

#         # base path of this script
#         self.base_path = os.path.dirname(os.path.abspath(__file__))

#         # Left image (optional)
#         left_img_path = os.path.join(self.base_path, "pic", "mainleft.png")
#         try:
#             img_left = Image.open(left_img_path).resize((1280, 720), Image.Resampling.NEAREST)
#             self.photoimg_left = ImageTk.PhotoImage(img_left)
#             f_lbl_left = Label(self.root, image=self.photoimg_left, bg="#0f1724")
#             f_lbl_left.place(x=0, y=55, width=1280, height=700)
#         except Exception:
#             f_lbl_left = Label(self.root, bg="#0f1724")
#             f_lbl_left.place(x=0, y=55, width=1280, height=700)

#         # Start recognition button
#         b1_title = Button(f_lbl_left, text="START FACE RECOGNITION", cursor="hand2",
#                          font=("Segoe UI", 10, "bold"),
#                          bg="#00B4D8", fg="white",
#                          activebackground="#0096c7", activeforeground="white",
#                          relief=FLAT,
#                          command=self.start_recognition_thread)
#         b1_title.place(x=480, y=500, width=300, height=40)

#         if AUTO_START:
#             self.start_recognition_thread()

#     def start_recognition_thread(self):
#         t = threading.Thread(target=self.face_recog, daemon=True)
#         t.start()

#     def mark_attendance(self, student_id, roll, department, name):
#         """Marks attendance only for recognized students"""
#         if name == "Unknown":
#             return  # skip unknown faces

#         path = os.path.join(self.base_path, "attendance_report", "attendance.csv")
#         os.makedirs(os.path.dirname(path), exist_ok=True)

#         with open(path, "a+", newline="\n") as f:
#             f.seek(0)
#             myDataList = f.readlines()
#             name_list = [line.split(",")[0] for line in myDataList]

#             # Only mark once per day per student
#             today = datetime.now().strftime("%d/%m/%Y")
#             already_marked = any(
#                 (line.split(",")[0] == name and line.split(",")[5] == today)
#                 for line in myDataList if line.strip()
#             )

#             if not already_marked:
#                 now = datetime.now()
#                 dtString = now.strftime("%H:%M:%S")
#                 f.writelines(f"\n{name},{roll},{student_id},{department},{dtString},{today},Present")
#                 messagebox.showinfo("Success", f"Attendance marked for {name}", parent=self.root)

#     # ====================================== Face Recognition =====================================
#     def face_recog(self):
#         def draw_boundary(img, classifier, scaleFactor, minNeighbors, text, color, clf):
#             gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#             features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
#             coord = []
#             for (x, y, w, h) in features:
#                 cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
#                 id, predict = clf.predict(gray_image[y:y + h, x:x + w])
#                 confidence = int((100 * (1 - predict / 300)))

#                 connect = mysql.connector.connect(host="localhost", user="root", password="harshvardhan", database="projectdatabase")
#                 mycursor = connect.cursor()

#                 mycursor.execute("SELECT Name, Roll, Department FROM student WHERE StudentID=%s", (str(id),))
#                 result = mycursor.fetchone()
#                 if result:
#                     n, r, d = result
#                     student_id = id
#                 else:
#                     n, r, d = "Unknown", "Unknown", "Unknown"
#                     student_id = "Unknown"

#                 if confidence > 50 and n != "Unknown":
#                     cv2.putText(img, f"STUDENT ID: {student_id}", (x, y - 100), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"Roll: {r}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"NAME: {n}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     cv2.putText(img, f"Department: {d}", (x, y - 25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
#                     self.mark_attendance(student_id, r, d, n)
#                 else:
#                     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
#                     cv2.putText(img, "UNKNOWN FACE", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

#                 coord = [x, y, w, h]
#             return coord

#         def recognize(img, clf, faceCascade):
#             if img is None:
#                 return None
#             coord = draw_boundary(img, faceCascade, 1.1, 10, "Face", (255, 25, 255), clf)
#             return img

#         faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
#         if faceCascade.empty():
#             messagebox.showerror("Error", "Could not load Haar Cascade file")
#             return

#         clf = cv2.face.LBPHFaceRecognizer_create()
#         if not os.path.exists("classifier.xml"):
#             messagebox.showerror("Error", "classifier.xml not found")
#             return
#         clf.read("classifier.xml")

#         # URL of mobile camera or 0 for laptop webcam
#         url = "http://192.168.31.80:8080/video"   # replace with your phone’s IP/port
#         video_cap = cv2.VideoCapture(url)
#         if not video_cap.isOpened():
#             messagebox.showerror("Error", "Cannot access webcam")
#             return

#         while True:
#             ret, img = video_cap.read()
#             if not ret:
#                 print("Failed to grab frame")
#                 break
#             img = cv2.resize(img, (640, 480))
#             img = recognize(img, clf, faceCascade)
#             if img is None:
#                 continue
#             cv2.imshow("Welcome to Face Recognition", img)
#             if cv2.waitKey(1) == 13:  # Enter key
#                 break

#         video_cap.release()
#         cv2.destroyAllWindows()

# if __name__ == "__main__":
#     root = Tk()
#     app = Face_Recognition(root)
#     root.mainloop()
