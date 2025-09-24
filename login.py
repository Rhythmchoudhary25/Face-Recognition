from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from main import Face_Recognition_System  # Make sure main.py is in the same folder

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.state('zoomed')  # Fullscreen

        # Variables
        self.username = StringVar()
        self.password = StringVar()

        # Background Image
        img_bg = Image.open("images/image16.jpg")
        img_bg = img_bg.resize((self.root.winfo_screenwidth(), self.root.winfo_screenheight()), Image.Resampling.LANCZOS)
        self.photo_bg = ImageTk.PhotoImage(img_bg)
        bg_label = Label(self.root, image=self.photo_bg)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Login Frame
        login_frame = Frame(self.root, bg="white")
        login_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=500, height=400)

        title = Label(login_frame, text="Login Here", font=("Helvetica", 20, "bold"), bg="white", fg="navy")
        title.place(x=160, y=30)

        # Username
        lbl_user = Label(login_frame, text="Username:", font=("Helvetica", 14), bg="white")
        lbl_user.place(x=50, y=100)
        txt_user = Entry(login_frame, textvariable=self.username, font=("Helvetica", 14), bd=2, relief="solid")
        txt_user.place(x=180, y=100, width=250)

        # Password
        lbl_pass = Label(login_frame, text="Password:", font=("Helvetica", 14), bg="white")
        lbl_pass.place(x=50, y=160)
        txt_pass = Entry(login_frame, textvariable=self.password, font=("Helvetica", 14), bd=2, relief="solid", show="*")
        txt_pass.place(x=180, y=160, width=250)

        # Buttons
        btn_login = Button(login_frame, text="Login", font=("Helvetica", 12, "bold"), bg="blue", fg="white",
                           command=self.login)
        btn_login.place(x=50, y=230, width=150, height=35)

        btn_forgot = Button(login_frame, text="Forgot Password", font=("Helvetica", 12, "bold"), bg="blue", fg="white",
                            command=self.forgot_password)
        btn_forgot.place(x=280, y=230, width=150, height=35)

        btn_newuser = Button(login_frame, text="New User", font=("Helvetica", 12, "bold"), bg="blue", fg="white",
                             command=self.new_user)
        btn_newuser.place(x=180, y=290, width=150, height=35)

        # Connect MySQL
        self.conn = mysql.connector.connect(host="localhost", user="root", password="#28March2003", database="face_recognizer")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INT AUTO_INCREMENT PRIMARY KEY,
                firstname VARCHAR(50),
                lastname VARCHAR(50),
                contact VARCHAR(20),
                username VARCHAR(50) UNIQUE,
                password VARCHAR(50),
                question VARCHAR(100),
                answer VARCHAR(100)
            )
        """)

    # Login Function
    def login(self):
        if self.username.get() == "" or self.password.get() == "":
            messagebox.showerror("Error", "All fields are required!")
        else:
            self.cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (self.username.get(), self.password.get()))
            row = self.cursor.fetchone()
            if row:
                messagebox.showinfo("Success", f"Welcome {self.username.get()}!")
                self.root.destroy()

                # Open main attendance system
                new_root = Tk()
                app = Face_Recognition_System(new_root)
                new_root.mainloop()
            else:
                messagebox.showerror("Error", "Invalid Username or Password!")

    # Forgot Password Placeholder
    def forgot_password(self):
        messagebox.showinfo("Forgot Password", "This feature is under development.")

    # New User Registration
    def new_user(self):
        new_win = Toplevel(self.root)
        new_win.title("New User Registration")
        new_win.geometry("500x600+500+100")
        new_win.resizable(False, False)

        # Variables
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_username_reg = StringVar()
        self.var_question = StringVar()
        self.var_answer = StringVar()
        self.var_password = StringVar()
        self.var_confirmpass = StringVar()

        Label(new_win, text="Register New User", font=("Helvetica", 16, "bold")).pack(pady=20)

        Label(new_win, text="First Name").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_fname, relief="solid").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Last Name").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_lname, relief="solid").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Contact No").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_contact, relief="solid").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Username").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_username_reg, relief="solid").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Select Security Question").pack(anchor=W, padx=20)
        combo_question = ttk.Combobox(new_win, textvariable=self.var_question, state="readonly",
                                  values=["Your First Pet Name", "Your Birth Place", "Your Best Friend"],
                                  font=("Helvetica", 12))
        combo_question.pack(padx=20, pady=5, fill=X)
        combo_question.set("Select Question")

        Label(new_win, text="Answer").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_answer, relief="solid").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Password").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_password, relief="solid", show="*").pack(padx=20, pady=5, fill=X)

        Label(new_win, text="Confirm Password").pack(anchor=W, padx=20)
        Entry(new_win, textvariable=self.var_confirmpass, relief="solid", show="*").pack(padx=20, pady=5, fill=X)

        Button(new_win, text="Register", bg="blue", fg="white", font=("Helvetica", 12, "bold"),
           command=self.register_user).pack(pady=20)

    def register_user(self):
        if self.var_fname.get() == "" or self.var_username_reg.get() == "" or self.var_question.get() == "Select Question" or self.var_password.get() == "" or self.var_confirmpass.get() == "":
            messagebox.showerror("Error", "All fields are required!", parent=self.root)
            return
    
        if self.var_password.get() != self.var_confirmpass.get():
            messagebox.showerror("Error", "Passwords do not match!", parent=self.root)
            return

        # Optional: connect to database (MySQL) to insert new user
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="#28March2003", database="face_recognizer")
            cursor = conn.cursor()

            # Check if username already exists
            cursor.execute("SELECT * FROM users WHERE username=%s", (self.var_username_reg.get(),))
            row = cursor.fetchone()
            if row != None:
                messagebox.showerror("Error", "Username already exists!", parent=self.root)
            else:
                cursor.execute("INSERT INTO users (first_name, last_name, contact, username, question, answer, password) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                           (
                               self.var_fname.get(),
                               self.var_lname.get(),
                               self.var_contact.get(),
                               self.var_username_reg.get(),
                               self.var_question.get(),
                               self.var_answer.get(),
                               self.var_password.get()
                           ))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "User registered successfully!", parent=self.root)
                # Reset form
                self.var_fname.set("")
                self.var_lname.set("")
                self.var_contact.set("")
                self.var_username_reg.set("")
                self.var_question.set("Select Question")
                self.var_answer.set("")
                self.var_password.set("")
                self.var_confirmpass.set("")
        except Exception as es:
            messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = LoginSystem(root)
    root.mainloop()