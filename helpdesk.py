from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
import cv2
from PIL import Image,ImageTk

class HelpDesk:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Help Desk")

        # ===== Background Image =====
        img_bg = Image.open("newimages/background.png")  # Use your bg image
        img_bg = img_bg.resize((1530, 790), Image.Resampling.LANCZOS)
        self.photo_bg = ImageTk.PhotoImage(img_bg)
        bg_lbl = Label(self.root, image=self.photo_bg)
        bg_lbl.place(x=0, y=0, width=1530, height=790)

        # ===== Title =====
        title = Label(self.root, text="HELP DESK", font=("Helvetica", 35, "bold"), bg="white", fg="navy")
        title.place(x=0, y=0, width=1530, height=50)

        # ===== Main Frame =====
        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        main_frame.place(x=400, y=120, width=700, height=500)

        # ===== Help Desk Information =====
        heading = Label(main_frame, text="We’re Here to Help!", font=("Helvetica", 20, "bold"), bg="white", fg="black")
        heading.place(x=0, y=20, width=700, height=30)

        contact_lbl = Label(main_frame, text="📞 Helpline Number: +91 xxxxxxxxxx", 
                            font=("Helvetica", 15), bg="white", fg="black", anchor="w")
        contact_lbl.place(x=50, y=100, width=600, height=30)

        email_lbl = Label(main_frame, text="✉️ Email Support: support@example.com", 
                          font=("Helvetica", 15), bg="white", fg="black", anchor="w")
        email_lbl.place(x=50, y=150, width=600, height=30)

        office_lbl = Label(main_frame, text="🏢 Office Address: XYZ Institute", 
                           font=("Helvetica", 15), bg="white", fg="black", anchor="w")
        office_lbl.place(x=50, y=200, width=600, height=30)

        working_lbl = Label(main_frame, text="🕒 Working Hours: Mon - Sat (9:00 AM - 6:00 PM)", 
                            font=("Helvetica", 15), bg="white", fg="black", anchor="w")
        working_lbl.place(x=50, y=250, width=600, height=30)

        developer_lbl = Label(main_frame, text="👩‍💻 Developer Contact: xyz", 
                              font=("Helvetica", 15), bg="white", fg="black", anchor="w")
        developer_lbl.place(x=50, y=300, width=600, height=30)

        note_lbl = Label(main_frame, text="For urgent issues, please call the helpline directly.", 
                         font=("Helvetica", 12, "italic"), bg="white", fg="red")
        note_lbl.place(x=50, y=370, width=600, height=30)


if __name__ == "__main__":
    root = Tk()
    obj = HelpDesk(root)
    root.mainloop()