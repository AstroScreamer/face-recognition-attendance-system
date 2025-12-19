from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2

class Face_Recognition:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Face Recognition System")

        # title
        title_lbl = Label(self.root,text="FACE RECOGNITION",font=("times new roman",30,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1300,height=45)

        # left image
        img_left = Image.open(r"Images\face_recognition.png")
        img_left = img_left.resize((550,600),Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl = Label(self.root,image=self.photoimg_left)
        f_lbl.place(x=0,y=55,width=550,height=600)
        
        # right image
        img_right = Image.open(r"Images\face-recognition.webp")
        img_right = img_right.resize((730,600),Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)

        f_lbl = Label(self.root,image=self.photoimg_right)
        f_lbl.place(x=550,y=55,width=730,height=600)
        
        # recognize button
        b1 = Button(f_lbl,text="FACE RECOGNITION",command=self.face_recog,cursor="hand2",font=("times new roman",13,"bold"),bg="darkgreen",fg="white")
        b1.place(x=260,y=530,width=200,height=40)


    # ============attendance function===========
    def mark_attendance(self,i,r,n,d):
        with open("attendance.csv", 'r+',newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split(',')
                name_list.append(entry[0])
            if ((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                now = datetime.now()
                d1 = now.strftime('%d/%m/%y')
                dtString = now.strftime('%H:%M:%S')
                f.writelines(f'\n{i},{r},{n},{d},{dtString},{d1},Present')


    # Function to recognize faces
    def face_recog(self):
        # Load the trained model and perform face recognition
        # This is a placeholder for the actual face recognition logic
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(host="localhost",username="root",password="@alok#321$_&",database="face_recognizer")
                my_cursor = conn.cursor()

                my_cursor.execute("select Name from student where Student_id="+str(id))
                n = my_cursor.fetchone()
                n = "+".join(n)
               
                my_cursor.execute("select Roll from student where Student_id="+str(id))
                r = my_cursor.fetchone()
                r = "+".join(r)

                my_cursor.execute("select Dep from student where Student_id="+str(id))
                d = my_cursor.fetchone()
                d = "+".join(d)
                
                my_cursor.execute("select Student_id from student where Student_id="+str(id))
                i = my_cursor.fetchone()
                i = "+".join(i)


                if confidence > 77:
                    cv2.putText(img, f"ID: {r}", (x, y - 70), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Roll: {r}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name: {n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Department: {d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    self.mark_attendance(i, r, n, d)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 255, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 15), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                
                coord = [x, y, w, h]
            return coord
        
        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
            return img
        
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face_LBPHFaceRecognizer.create()
        clf.read("classifier.xml")
        
        # Load the classifier
        # Start video capture
        # This is a placeholder for the actual video capture logic
        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            if cv2.waitKey(1) == 13:  # Enter key to exit
                break
        
        # Release the video capture and close windows
        video_cap.release()
        cv2.destroyAllWindows()




if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()