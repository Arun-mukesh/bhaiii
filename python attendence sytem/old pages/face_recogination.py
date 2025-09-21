# DATE :13/09/2025 [ PHELE JOO KIYA THA USS KA FILE HE DELETE HOGA YA :]
# AUTHOR : ARUN
# PLAYLISTVIDEO: 06 ON DONE


from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from studentpage import student
import mysql.connector # sql connector NEW added [ ARUN ]
import ctypes # for no maximize and minimize
import sys # for no maximize and minimize
import os
from tkinter import messagebox
import numpy as np
import cv2



# import mysql.connctor

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.resizable(False, False)  # Disable resizing (no maximize or resize)

        self.root.title("Face Recognition System")



      # Title label for FACE RECOGNITION 
        title_lbl = Label(
            self.root,
            text="FACE RECOGNITION",
            font=("SAIBA-45", 24, "bold"),
            bg="#0f1724",
            fg="green",
            # anchor="w",
            # justify="left"
        )
        title_lbl.place(x=0, y=0, width=1280, height=55)  


        # adding 1 img [img that comes in left ]
        img_top = Image.open(r"./pic/multpeople1.jpg").resize((650, 700), Image.Resampling.NEAREST)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=650, height=700) 

        # adding 2 img [img that comes in right]
        img_top = Image.open(r"./pic/multpeople1.jpg").resize((950, 700), Image.Resampling.NEAREST)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=650, y=55, width=950, height=700)


        # button for 2 img train
        b1_title = Button(f_lbl, text="TRAIN DATA SET",cursor="hand2", font=("tahoma", 12, "bold"), bg="#0f1724", fg="#00B4D8")
        b1_title.place(x=365, y=620, width=200, height=40)



#====================================== Face_Recognition =====================================

    def face_recog(self):
        def draw_boundray(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)

            coord=[]

            for (x,y,w,h) in features:
                cv2.rectangle(img(x,y),(x+w,y+h),(0,255,0),3)# to create a rectangle
                id,predict=clf.predict(gray_image[y:y+h,x:x+w])  
                confidence=int((100*(1-predict/300)))

                conn = mysql.connector.connect(host="localhost", username="root", password="harshvardhan",
                                               database="projectdatabase")
                mycursor = conn.cursor()

                # data for NAME
                mycursor.execute("select Name from student where StudentID="+str(id) )
                n=mycursor.fatchone()# featch the data form data base
                n="+".join(n) 

                # data for Roll
                mycursor.execute("select Roll from student where StudentID="+str(id) )
                r=mycursor.fatchone()# featch the data form data base
                r="+".join(r)

                # data for Department
                mycursor.execute("select Department from student where StudentID="+str(id) )
                d=mycursor.fatchone()# featch the data form data base
                d="+".join(d)
                
                #  to check the face is in the data base or not 
                if confidence>87:
                    cv2.putText(img,f"Roll:{r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)# face ke uper jo data dekha tha hai vo [ ROLLNO ]
                    cv2.putText(img,f"NAME:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)# face ke uper jo data dekha tha hai vo [ NAME ]
                    cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)# face ke uper jo data dekha tha hai vo [ Department ]
                else:# ager jo face dekha rha hai vo data base mai nahi hai tho " RED COLOUR KA rectangle AAYEGA  "
                    cv2.rectangle(img(x,y),(x+w,y+h),(0,0,255),3)# to created a rectangle
                    cv2.putText(img,"UNKOWN FACE ",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                coord=[x,y,w,y]

            return coord 
        # this funcation is to do not repeat you self        
        def recognixe(img,clf,faceCascade):
            coord=draw_boundray(img,faceCascade,1.1,10,(255,255,255),"FACE",clf)
            return img

        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")#file pass kar na hai 
        clf=cv2.face.LBPHFaceRecognizer_create() 
        clf.read("classifier.xml")


        # to open the camera
        video_cap=cv2.BideoCapture(0) 

        while True:
            ret,img=video_cap.read()
            img=recognixe(img,clf,faceCascade)
            cv2.imshow("Wlecome to Face Recognition",img)

            if cv2.waitKey(1)==13:
                break
            video_cap.release()
            cv2.destroyALLWindoes() 


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()        