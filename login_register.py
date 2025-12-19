from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector

class Register:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1280x700+0+0")
        self.root.title("Register")

        # Variables
        self.f_name = StringVar()
        self.l_name = StringVar()
        self.contact = StringVar()
        self.email = StringVar()
        self.security_ques = StringVar()
        self.security_ans = StringVar()
        self.password = StringVar()
        self.confirm_password = StringVar()
        self.check = IntVar()

        # Background Image
        self.bg = ImageTk.PhotoImage(file="images/bg.jpg")
        bg_label = Label(self.root, image=self.bg)
        bg_label.place(x=0, y=0, width=1280, height=700)


        self.img = ImageTk.PhotoImage(file="images/img.jpeg")
        img_label = Label(self.root, image=self.img)
        img_label.place(x=50, y=80, width=470, height=550)

        # Register Frame
        frame = Frame(self.root, bg="white")
        frame.place(x=520, y=80, width=600, height=550)
        register_label = Label(frame, text="Register Here", font=("times new roman", 20, "bold"), bg="white", fg="black")
        register_label.place(x=20, y=20)

        # Labels and Entries
        first_name_label = Label(frame, text="First Name", font=("times new roman", 15, "bold"), bg="white", fg="black")
        first_name_label.place(x=30, y=80)
        first_name_entry = ttk.Entry(frame, textvariable=self.f_name, font=("times new roman", 15), width=20)
        first_name_entry.place(x=30, y=110)

        last_name_label = Label(frame, text="Last Name", font=("times new roman", 15, "bold"), bg="white", fg="black")
        last_name_label.place(x=300, y=80)
        last_name_entry = ttk.Entry(frame, textvariable=self.l_name, font=("times new roman", 15), width=20)
        last_name_entry.place(x=300, y=110)

        contact_label = Label(frame, text="Contact No", font=("times new roman", 15, "bold"), bg="white", fg="black")
        contact_label.place(x=30, y=150)
        contact_entry = ttk.Entry(frame, textvariable=self.contact, font=("times new roman", 15), width=20)
        contact_entry.place(x=30, y=180)

        email_label = Label(frame, text="Email", font=("times new roman", 15, "bold"), bg="white", fg="black")
        email_label.place(x=300, y=150)
        email_entry = ttk.Entry(frame, textvariable=self.email, font=("times new roman", 15), width=20)
        email_entry.place(x=300, y=180)

        security_question_label = Label(frame, text="Select Security Questions",font=("times new roman", 15, "bold"), bg="white", fg="black")
        security_question_label.place(x=30, y=220)
        security_question_combo = ttk.Combobox(frame, textvariable=self.security_ques, font=("times new roman", 15), state='readonly', width=18)
        security_question_combo['values'] = ("Select", "Your Birth Place", "Your First School", "Your Favorite Color","Your Pet's Name")
        security_question_combo.place(x=30, y=250)
        security_question_combo.current(0)

        security_answer_label = Label(frame, text="Security Answer", font=("times new roman", 15, "bold"), bg="white", fg="black")
        security_answer_label.place(x=300, y=220)
        security_answer_entry = ttk.Entry(frame, textvariable=self.security_ans, font=("times new roman", 15), width=20)
        security_answer_entry.place(x=300, y=250)

        password_label = Label(frame, text="Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        password_label.place(x=30, y=290)
        password_entry = ttk.Entry(frame, textvariable=self.password, font=("times new roman", 15), width=20)
        password_entry.place(x=30, y=320)

        confirm_password_label = Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        confirm_password_label.place(x=300, y=290)
        confirm_password_entry = ttk.Entry(frame, textvariable=self.confirm_password, font=("times new roman", 15), width=20)
        confirm_password_entry.place(x=300, y=320)


        # check button
        check_button = Checkbutton(frame, variable=self.check, text="I Agree to the Terms & Conditions", font=("times new roman", 12),onvalue=1, offvalue=0, bg="white", fg="black")
        check_button.place(x=30, y=370)

        # button
        img = Image.open("images/register.png")
        img = img.resize((200, 150), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        register_button = Button(frame, image=self.photoimg, command=self.register_user, borderwidth=0, cursor="hand2", bg="white", activebackground="white")
        register_button.place(x=30, y=400)

        img1 = Image.open("images/login.png")
        img1 = img1.resize((200, 150), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        login_button = Button(frame, image=self.photoimg1, command=self.return_to_login, font=("times new roman", 15, "bold"), bg="white", activebackground="white", cursor="hand2", borderwidth=0)
        login_button.place(x=300, y=400)



    # Functionality for Register Button
    def register_user(self):
        if self.f_name.get() == "" or self.l_name.get() == "" or self.contact.get() == "" or self.email.get() == "" or self.security_ques.get() == "Select" or self.security_ans.get() == "" or self.password.get() == "" or self.confirm_password.get() == "":
            messagebox.showerror("Error", "All fields are required",parent=self.root)
        elif self.password.get() != self.confirm_password.get():
            messagebox.showerror("Error", "Passwords do not match",parent=self.root)
        elif self.check.get() == 0:
            messagebox.showerror("Error", "Please agree to the terms and conditions",parent=self.root)
        else:
            # Database connection and insertion logic here
            conn = mysql.connector.connect(host="localhost",username="root",password="@alok#321$_&",database="registration")
            cursor = conn.cursor()
            query = "SELECT * FROM register WHERE email = %s"
            cursor.execute(query, (self.email.get(),))
            row = cursor.fetchone()
            if row is not None:
                messagebox.showerror("Error", "User already exists with this email",parent=self.root)
                return
            else:
                cursor.execute("INSERT INTO register values (%s, %s, %s, %s, %s, %s, %s)",
                            (self.f_name.get(), self.l_name.get(), self.contact.get(), self.email.get(), self.security_ques.get(), self.security_ans.get(), self.password.get()))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Registration Successful",parent=self.root)

    
    def return_to_login(self):
        self.root.destroy()
    
    

    
if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()