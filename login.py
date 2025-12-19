from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
from login_register import Register
from main import Face_Recognition_System


class Login:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Login")

        bg_img = Image.open(r"Images\login_bg.jpg")
        bg_img = bg_img.resize((1280,700),Image.Resampling.LANCZOS)
        self.photobg_img = ImageTk.PhotoImage(bg_img)

        bg_lbl = Label(self.root,image=self.photobg_img)
        bg_lbl.place(x=0,y=0,width=1280,height=700)
        
        # frame
        main_frame = Frame(bg_lbl,bd=2,bg="black")
        main_frame.place(x=450,y=130,width=340,height=450)

        img1 = Image.open(r"Images\login_icon.png")
        img1 = img1.resize((100,100),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        img1_lbl = Label(self.root,image=self.photoimg1,bg="black",borderwidth=0)
        img1_lbl.place(x=570,y=135,width=100,height=100)
        
        get_str = Label(main_frame,text="Get Started",font=("times new roman",20,"bold"),fg="white",bg="black")
        get_str.place(x=95,y=95)

        # label
        username_lbl = Label(main_frame,text="Username",font=("times new roman",15,"bold"),fg="white",bg="black")
        username_lbl.place(x=75,y=150)

        self.txt_user = ttk.Entry(main_frame,font=("times new roman",15,"bold"))
        self.txt_user.place(x=50,y=180,width=240,height=35)

        password_lbl = Label(main_frame,text="Password",font=("times new roman",15,"bold"),fg="white",bg="black")
        password_lbl.place(x=75,y=217)

        self.txt_pass = ttk.Entry(main_frame,font=("times new roman",15,"bold"),show="*")
        self.txt_pass.place(x=50,y=245,width=240,height=35)

        # icon images
        img2 = Image.open(r"Images\login_icon.png")
        img2 = img2.resize((25,25),Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        img2_lbl = Label(main_frame,image=self.photoimg2,bg="black",borderwidth=0)
        img2_lbl.place(x=50,y=153,width=25,height=25)

        img3 = Image.open(r"Images\password_icon.png")
        img3 = img3.resize((25,25),Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        img3_lbl = Label(main_frame,image=self.photoimg3,bg="black",borderwidth=0)
        img3_lbl.place(x=50,y=220,width=25,height=25)

        # login button
        login_btn = Button(main_frame,text="Login",command=self.login_function,font=("times new roman",15,"bold"),fg="white",bg="blue",cursor="hand2",bd=3,relief=RIDGE,activebackground="blue",activeforeground="white")
        login_btn.place(x=120,y=300,width=100,height=35)

        # register button
        register_btn = Button(main_frame,text="Register",command=self.register_window,font=("times new roman",15,"bold"),fg="white",bg="black",cursor="hand2",borderwidth=0,activebackground="black",activeforeground="white")
        register_btn.place(x=120,y=350,width=100)

        # forgot password button
        forgot_btn = Button(main_frame,text="Forgot Password",command=self.forgot_password,font=("times new roman",15,"bold"),fg="white",bg="black",cursor="hand2",borderwidth=0,activebackground="black",activeforeground="white")
        forgot_btn.place(x=100,y=400,width=150)


    # register button function
    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)
    
    # login button function
    def login_function(self):
        username = self.txt_user.get()
        password = self.txt_pass.get()
        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            conn = mysql.connector.connect(host="localhost",username="root",password="@alok#321$_&",database="registration")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM register WHERE email = %s AND password = %s", 
                        (username, password))
            row = cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Invalid Username or Password")
            else:
                open_main = messagebox.askyesno("Login", "Access Granted! Do you want to open the application?")
                if open_main>0:
                    self.root.withdraw()
                    self.new_window = Toplevel(self.root)
                    self.app = Face_Recognition_System(self.new_window)
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()
            self.txt_user.delete(0, END)
            self.txt_pass.delete(0, END)

    # reset password
    def reset_password(self):
        if self.combo_security_Q.get()=="Select":
            messagebox.showerror("Error","Select security question",parent=self.root2)
        elif self.txt_security_A.get()=="":
            messagebox.showerror("Error","Please enter the answer",parent=self.root2)
        elif self.txt_newpass.get()=="":
            messagebox.showerror("Error","Please enter the new password",parent=self.root2)
        elif self.txt_confirmpass.get()=="":
            messagebox.showerror("Error","Please confirm the new password",parent=self.root2)
        elif self.txt_newpass.get() != self.txt_confirmpass.get():
            messagebox.showerror("Error","Passwords do not match",parent=self.root2)
        else:
            try:
                conn = mysql.connector.connect(host="localhost",username="root",password="@alok#321$_&",database="registration")
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM register WHERE email=%s AND security_ques=%s AND security_ans=%s",
                               (self.txt_user.get(), self.combo_security_Q.get(), self.txt_security_A.get()))
                row = cursor.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Security question and answer do not match",parent=self.root2)
                else:
                    cursor.execute("UPDATE register SET password=%s WHERE email=%s",
                                   (self.txt_newpass.get(), self.txt_user.get()))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Password reset successful",parent=self.root2)
                    self.root2.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Error due to: {str(e)}",parent=self.root2)

    # forgot password button function
    def forgot_password(self):
        if self.txt_user.get() == "":
            messagebox.showerror("Error", "Please enter your username (email) to reset password")
        else:
            conn = mysql.connector.connect(host="localhost",username="root",password="@alok#321$_&",database="registration")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM register WHERE email=%s", (self.txt_user.get(),))
            row = cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "User name not found, enter the valid user name",)
            else:
                conn.close()
                self.root2 = Toplevel()
                self.root2.title("Reset Password")
                self.root2.geometry("460x300+600+300")
                self.root2.resizable(False, False)
                    
                security_question_label = Label(self.root2, text="Select Security Questions",font=("times new roman", 15, "bold"))               
                security_question_label.place(x=10, y=30)
                security_question_combo = ttk.Combobox(self.root2, font=("times new roman", 15), state='readonly', width=18)
                security_question_combo['values'] = ("Select", "Your Birth Place", "Your First School", "Your Favorite Color","Your Pet's Name")
                security_question_combo.place(x=240, y=30)
                security_question_combo.current(0)

                security_answer_label = Label(self.root2, text="Security Answer", font=("times new roman", 15, "bold"))
                security_answer_label.place(x=10, y=80)
                security_answer_entry = ttk.Entry(self.root2, font=("times new roman", 15), width=20)
                security_answer_entry.place(x=240, y=80)
                    
                new_pass_label = Label(self.root2, text="New Password", font=("times new roman", 15, "bold"))
                new_pass_label.place(x=10, y=130)
                new_pass_entry = ttk.Entry(self.root2, font=("times new roman", 15), width=20)
                new_pass_entry.place(x=240, y=130)
                    
                confirm_pass_label = Label(self.root2, text="Confirm New Password", font=("times new roman", 15, "bold"))
                confirm_pass_label.place(x=10, y=180)
                confirm_pass_entry = ttk.Entry(self.root2, font=("times new roman", 15))
                confirm_pass_entry.place(x=240, y=180)
                    
                reset_btn = Button(self.root2, text="Reset", font=("times new roman", 15, "bold"),fg="white",bg="blue",cursor="hand2",bd=3,relief=RIDGE,activebackground="blue",activeforeground="white")
                reset_btn.place(x=175, y=230, width=100)




if __name__ == "__main__":
    root = Tk()
    obj = Login(root)
    root.mainloop()