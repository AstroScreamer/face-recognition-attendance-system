from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog


myDataList = []
class Attendance:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Face Recognition System")
        
        # ===========variables===========
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_status = StringVar()


        # first image
        img = Image.open(r"Images\student_6.jpeg")
        img = img.resize((640,200),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=640,height=200)

        # sencond image
        img1 = Image.open(r"Images\student_2.jpeg")
        img1 = img1.resize((640,200),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root,image=self.photoimg1)
        f_lbl.place(x=640,y=0,width=640,height=200)

        # background image
        img2 = Image.open(r"Images\bg.png")
        img2 = img2.resize((1300,500),Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root,image=self.photoimg2)
        bg_img.place(x=0,y=200,width=1300,height=500)

        # title
        title_lbl = Label(bg_img,text="ATTENDANCE MANAGEMENT SYSTEM",font=("times new roman",30,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1300,height=45)

        main_frame = Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=5,y=50,width=1270,height=440)

        # left label frame
        left_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="Student Attendance Details",font=("times new roman",12,"bold"))
        left_frame.place(x=10,y=10,width=625,height=425)

        img_left = Image.open(r"Images\student_4.jpeg")
        img_left = img_left.resize((615,130),Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl = Label(left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=615,height=100)

        # Add more widgets to Left_frame as needed
        left_inside_frame = LabelFrame(left_frame,bd=2,relief=RIDGE,font=("times new roman",12,"bold"))
        left_inside_frame.place(x=5,y=100,width=615,height=300)

        # attendance_id
        attendance_id_label = Label(left_inside_frame,text="AttendanceID:",font=("times new roman",10,"bold"),bg="white")
        attendance_id_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        attendance_id_entry = Entry(left_inside_frame,width=20,textvariable=self.var_atten_id,font=("times new roman",10,"bold"))
        attendance_id_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        # roll number
        roll_label = Label(left_inside_frame,text="Roll No:",font=("times new roman",10,"bold"),bg="white")
        roll_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        atten_roll = Entry(left_inside_frame,width=20,textvariable=self.var_atten_roll,font=("times new roman",10,"bold"))
        atten_roll.grid(row=0,column=3,padx=10,pady=5,sticky=W)
       
        # name
        name_label = Label(left_inside_frame,text="Name:",font=("times new roman",10,"bold"),bg="white")
        name_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        atten_name = Entry(left_inside_frame,width=20,textvariable=self.var_atten_name,font=("times new roman",10,"bold"))
        atten_name.grid(row=1,column=1,padx=10,pady=5,sticky=W)
        
        # department
        dep_label = Label(left_inside_frame,text="Department:",font=("times new roman",10,"bold"),bg="white")
        dep_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        atten_dep = Entry(left_inside_frame,width=20,textvariable=self.var_atten_dep,font=("times new roman",10,"bold"))
        atten_dep.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        # time
        time_label = Label(left_inside_frame,text="Time:",font=("times new roman",10,"bold"),bg="white")
        time_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        atten_time = Entry(left_inside_frame,width=20,textvariable=self.var_atten_time,font=("times new roman",10,"bold"))
        atten_time.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        # date
        date_label = Label(left_inside_frame,text="Date:",font=("times new roman",10,"bold"),bg="white")
        date_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        atten_date = Entry(left_inside_frame,width=20,textvariable=self.var_atten_date,font=("times new roman",10,"bold"))
        atten_date.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        # attendance
        attendance_label = Label(left_inside_frame,text="Attendance Status:",font=("times new roman",10,"bold"),bg="white")
        attendance_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        # attendance status
        self.atten_status = ttk.Combobox(left_inside_frame,textvariable=self.var_atten_status,font=("times new roman",10,"bold"),state='readonly',width=17)
        self.atten_status['values'] = ("Status","Present","Absent")
        self.atten_status.grid(row=3,column=1,padx=10,pady=5,sticky=W)
        self.atten_status.current(0)

        # buttons frame
        btn_frame = Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=3,y=250,width=615,height=25)

        import_csv_btn = Button(btn_frame,text="Import csv",command=self.import_csv,width=20,font=("times new roman",10,"bold"),bg="blue",fg="white")
        import_csv_btn.grid(row=0,column=0)

        export_csv_btn = Button(btn_frame,text="Export csv",command=self.export_csv,width=20,font=("times new roman",10,"bold"),bg="blue",fg="white")
        export_csv_btn.grid(row=0,column=1)

        update_btn = Button(btn_frame,text="Update",command=self.update_data,width=20,font=("times new roman",10,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=2)

        reset_btn = Button(btn_frame,text="Reset",command=self.reset,width=21,font=("times new roman",10,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)



        # right label frame
        right_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="Attendance Details",font=("times new roman",12,"bold"))
        right_frame.place(x=640,y=10,width=625,height=425)

        table_frame = Frame(right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=0,width=615,height=400)

        # Scrollbar table
        scroll_x = ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.attendance_report_table = ttk.Treeview(table_frame,columns=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.attendance_report_table.xview)
        scroll_y.config(command=self.attendance_report_table.yview)

        self.attendance_report_table.heading("id",text="Attendance ID")
        self.attendance_report_table.heading("roll",text="Roll No")
        self.attendance_report_table.heading("name",text="Name")
        self.attendance_report_table.heading("department",text="Department")
        self.attendance_report_table.heading("time",text="Time")
        self.attendance_report_table.heading("date",text="Date")
        self.attendance_report_table.heading("attendance",text="Attendance Status")
        
        self.attendance_report_table['show'] = 'headings'
        
        self.attendance_report_table.column("id",width=100)
        self.attendance_report_table.column("roll",width=100)
        self.attendance_report_table.column("name",width=100)
        self.attendance_report_table.column("department",width=100)
        self.attendance_report_table.column("time",width=100)
        self.attendance_report_table.column("date",width=100)
        self.attendance_report_table.column("attendance",width=120)

        self.attendance_report_table.pack(fill=BOTH,expand=1)

        self.attendance_report_table.bind("<ButtonRelease-1>",self.get_cursor)

    # fetch data
    def fetch_data(self,rows):
        self.attendance_report_table.delete(*self.attendance_report_table.get_children())
        for i in rows:
            self.attendance_report_table.insert('',END,values=i)
    
    # import csv
    def import_csv(self):
        global myDataList
        myDataList.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",filetypes=(("CSV file", "*.csv"), ("All files", "*.*")),parent=self.root)   

        if fln == "":
            return
        
        try:
            with open(fln, 'r') as file:
                csv_read = csv.reader(file, delimiter=',')
                for row in csv_read:
                    myDataList.append(row)
                self.fetch_data(myDataList)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read CSV file: {str(e)}", parent=self.root)

    # export csv
    def export_csv(self):
        try:
            if len(myDataList) < 1:
                messagebox.showerror("Error", "No data found to export", parent=self.root)
                return False
            
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV", filetypes=(("CSV file", "*.csv"), ("All files", "*.*")), defaultextension=".csv", parent=self.root)
        
            with open(fln, mode='w', newline='') as file:
                exp_write = csv.writer(file, delimiter=',')
                for row in myDataList:
                    exp_write.writerow(row)
                messagebox.showinfo("Success", "Data exported to "+os.path.basename(fln)+" successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export CSV file: {str(e)}", parent=self.root)    

    def get_cursor(self, event=""):
        cursor_row = self.attendance_report_table.focus()
        content = self.attendance_report_table.item(cursor_row)
        row = content['values']

        self.var_atten_id.set(row[0])
        self.var_atten_roll.set(row[1])
        self.var_atten_name.set(row[2])
        self.var_atten_dep.set(row[3])
        self.var_atten_time.set(row[4])
        self.var_atten_date.set(row[5])
        self.var_atten_status.set(row[6])


    # update function
    def update_data(self):
        for i, row in enumerate(myDataList):
            if row[0] == self.var_atten_id.get():
                myDataList[i] = [
                    self.var_atten_id.get(),
                    self.var_atten_roll.get(),
                    self.var_atten_name.get(),
                    self.var_atten_dep.get(),
                    self.var_atten_time.get(),
                    self.var_atten_date.get(),
                    self.var_atten_status.get()
                ]
                messagebox.showinfo("Success", "Attendance updated successfully", parent=self.root)
                self.reset()
                break
            else:
                messagebox.showerror("Error", "Attendance ID not found", parent=self.root)
                return
        self.fetch_data(myDataList)

    # Reset function
    def reset(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_status.set("Status")
        self.fetch_data(myDataList)   

    
if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()