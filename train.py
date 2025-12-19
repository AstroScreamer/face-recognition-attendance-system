from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Face Recognition System")

        # title
        title_lbl = Label(self.root,text="TRAIN DATA SET",font=("times new roman",30,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1300,height=45)

        # top image
        img_top = Image.open(r"Images\train.jpg")
        img_top = img_top.resize((1300,250),Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=1300,height=250)
        
        # bottom image
        img_bottom = Image.open(r"Images\people.jpeg")
        img_bottom = img_bottom.resize((1300,350),Image.Resampling.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root,image=self.photoimg_bottom)
        f_lbl.place(x=0,y=350,width=1300,height=345)

        # train button
        b1 = Button(self.root,text="TRAIN DATA",command=self.train_classifier,cursor="hand2",font=("times new roman",30,"bold"),bg="red",fg="white")
        b1.place(x=0,y=305,width=1300,height=45)

    # Function to train the classifier
    def train_classifier(self):
        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
        
        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L') # Convert to grayscale
            image_np = np.array(img, 'uint8')
            img_id = int(os.path.split(image)[1].split('.')[1])

            faces.append(image_np)
            ids.append(img_id)
            cv2.imshow("Training",image_np)
            cv2.waitKey(1)==13
            
        # Convert lists to numpy arrays
        ids = np.array(ids)

        # Train the model
        clf = cv2.face_LBPHFaceRecognizer.create()
        clf.train(faces, ids) 
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!!")  


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()