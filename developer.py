from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox



class Developer:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Face Recognition System")

        # title
        title_lbl = Label(self.root,text="DEVELOPER",font=("times new roman",30,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=1300,height=45)

        # top image
        img_top = Image.open(r"Images\developer_page.png")
        img_top = img_top.resize((1300,640),Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=1300,height=640)

        # frame
        main_frame = Frame(f_lbl,bd=2,bg="white")
        main_frame.place(x=860,y=0,width=400,height=440)

        # developer information
        dev_label = Label(main_frame,text="Hello - my name is Alok",font=("times new roman",15,"bold"),bg="white")
        dev_label.place(x=0,y=5)

        dev_label = Label(main_frame,text="I am full stack developer.",font=("times new roman",15,"bold"),bg="white")
        dev_label.place(x=0,y=35)
        
        dev_label = Label(main_frame,text="Ping me at alokkumarnishad7266@gmail.com",font=("times new roman",15,"bold"),bg="white")
        dev_label.place(x=0,y=65)

        img = Image.open(r"Images\team.png")
        img = img.resize((400,345),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(main_frame,image=self.photoimg)
        f_lbl.place(x=0,y=95,width=400,height=345)



if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()