from time import strftime
from datetime import datetime
from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from students import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from chatbot import ChatBot
import os
import tkinter
import subprocess

class Face_Recognition_System:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Face Recognition System")
        
        # first image
        img = Image.open(r"Images\standford.jpeg")
        img = img.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=130)

        # sencond image
        img1 = Image.open(r"Images\face-recognition.jpeg")
        img1 = img1.resize((450,130),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root,image=self.photoimg1)
        f_lbl.place(x=400,y=0,width=450,height=130)


        # third image
        img2 = Image.open(r"Images\UCLA.jpeg")
        img2 = img2.resize((450,130),Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root,image=self.photoimg2)
        f_lbl.place(x=840,y=0,width=450,height=130)


        # background image
        img3 = Image.open(r"Images\bg.png")
        img3 = img3.resize((1300,570),Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1300,height=570)

        title_lbl = Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("times new roman",30,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1300,height=45)


        # time
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000, time)   
        
        lbl = Label(bg_img,font=("times new roman",14,"bold"),bg="white",fg="blue")
        lbl.place(x=0,y=41,width=110,height=50)
        time()

        
        # student button
        img4 = Image.open(r"Images\students.png")
        img4 = img4.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=130,y=100,width=180,height=180)

        b1_1 = Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=130,y=250,width=180,height=30)

        
        # face recognition button
        img5 = Image.open(r"Images\face_recognition.png")
        img5 = img5.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1 = Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_recognition)
        b1.place(x=410,y=100,width=180,height=180)

        b1_1 = Button(bg_img,text="Face Recognition",command=self.face_recognition,cursor="hand2",font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=410,y=250,width=180,height=30)

       
        # attendance button
        img6 = Image.open(r"Images\attendance.png")
        img6 = img6.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1 = Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b1.place(x=690,y=100,width=180,height=180)

        b1_1 = Button(bg_img,text="Attendance",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=690,y=250,width=180,height=30)



        # chatbot button
        img7 = Image.open(r"Images\chatbot_bg.jpg")
        img7 = img7.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1 = Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.chatbot_data)
        b1.place(x=970,y=100,width=180,height=180)

        b1_1 = Button(bg_img,text="Chatbot",cursor="hand2",command=self.chatbot_data,font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=970,y=250,width=180,height=30)


        # train data button
        img8 = Image.open(r"Images\train_data.jpeg")
        img8 = img8.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1 = Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b1.place(x=130,y=315,width=180,height=180)

        b1_1 = Button(bg_img,text="Train Data",command=self.train_data,cursor="hand2",font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=130,y=465,width=180,height=30)

        
        # photos button
        img9 = Image.open(r"Images\photos.jpg")
        img9 = img9.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1 = Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b1.place(x=410,y=315,width=180,height=180)

        b1_1 = Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=410,y=465,width=180,height=30)

       
        # developer button
        img10 = Image.open(r"Images\developer.png")
        img10 = img10.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b1 = Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.developer_data)
        b1.place(x=690,y=315,width=180,height=180)

        b1_1 = Button(bg_img,text="Developer",cursor="hand2",command=self.developer_data,font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=690,y=465,width=180,height=30)


        # exit button
        img11 = Image.open(r"Images\exit.png")
        img11 = img11.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1 = Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.exit_confirmed)
        b1.place(x=970,y=315,width=180,height=180)

        b1_1 = Button(bg_img,text="Exit",cursor="hand2",command=self.exit_confirmed,font=("times new roman",15,"bold"),bg="grey",fg="white")
        b1_1.place(x=970,y=465,width=180,height=30)


    def open_img(self):
        os.startfile("data")

    def exit_confirmed(self):
        self.exit_confirmed = tkinter.messagebox.askyesno("Face Recognition","Are you sure you want to exit?",parent=self.root)
        if self.exit_confirmed > 0:
            self.root.destroy()
            subprocess.Popen(["python", "login.py"])
        else:
            return


       
    # ========================function buttons=============

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)
    
    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)
    
    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def chatbot_data(self):
        self.new_window = Toplevel(self.root)
        self.app = ChatBot(self.new_window)

        
        

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()