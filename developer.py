from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
import cv2
from PIL import Image,ImageTk


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Developer Information")

        # ======= Background Image =======
        img_bg = Image.open("newimages/background.png")  # Replace with your bg image
        img_bg = img_bg.resize((1530, 790), Image.Resampling.LANCZOS)
        self.photo_bg = ImageTk.PhotoImage(img_bg)
        bg_lbl = Label(self.root, image=self.photo_bg)
        bg_lbl.place(x=0, y=0, width=1530, height=790)

        # ======= Title =======
        title = Label(self.root, text="DEVELOPER", font=("DM Serif Text", 35, "bold"), bg="white", fg="navy")
        title.place(x=0, y=0, width=1530, height=50)

        # ======= Developer Info Frame =======
        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        main_frame.place(x=400, y=100, width=700, height=550)

        # --- Profile Image ---
        try:
            img_profile = Image.open("newimages/developer.png")  # Replace with your profile image
            img_profile = img_profile.resize((200, 200), Image.Resampling.LANCZOS)
            self.photo_profile = ImageTk.PhotoImage(img_profile)
            profile_lbl = Label(main_frame, image=self.photo_profile, bd=2, relief=RIDGE)
            profile_lbl.place(x=250, y=20, width=200, height=200)
        except:
            pass  # If no profile image, ignore

        # --- Info Labels ---
        info_title = Label(main_frame, text="Your Name", font=("Helvetica", 20, "bold"), bg="white", fg="black")
        info_title.place(x=0, y=240, width=700, height=30)

        role_lbl = Label(main_frame, text="Role: xyz", font=("Helvetica", 15), bg="white", fg="black")
        role_lbl.place(x=0, y=290, width=700, height=25)

        contact_lbl = Label(main_frame, text="Contact: xxxxxxxxxx", font=("Helvetica", 15), bg="white", fg="black")
        contact_lbl.place(x=0, y=330, width=700, height=25)

        email_lbl = Label(main_frame, text="Email: xyz@example.com", font=("Helvetica", 15), bg="white", fg="black")
        email_lbl.place(x=0, y=370, width=700, height=25)

        github_lbl = Label(main_frame, text="GitHub: github.com", font=("Helvetica", 15), bg="white", fg="black")
        github_lbl.place(x=0, y=410, width=700, height=25)

        linkedin_lbl = Label(main_frame, text="LinkedIn: linkedin.com", font=("Helvetica", 15), bg="white", fg="black")
        linkedin_lbl.place(x=0, y=450, width=700, height=25)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()