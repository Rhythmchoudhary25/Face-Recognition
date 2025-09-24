from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageDraw, ImageFont
import tkinter
import tkinter.messagebox
import os
from student import Student 
from train import Train
from face_detector import FaceApp  # type: ignore
from attendance import Attendance
from developer import Developer
from helpdesk import HelpDesk
from time import strftime
from datetime import datetime

class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # load & resize background
        img3 = Image.open("newimages/background.png")
        img3 = img3.resize((1530, 790), Image.Resampling.LANCZOS)

        # draw the heading text directly onto the background image
        draw = ImageDraw.Draw(img3)

        # try to use a TTF font for nicer text; fallback to default if not found
        try:
            font = ImageFont.truetype("arialbd.ttf", 52)
        except Exception:
            try:
                font = ImageFont.truetype("arial.ttf", 52)
            except Exception:
                font = ImageFont.load_default()

        title_text = "FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE"

        bbox = draw.textbbox((0, 0), title_text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]

        x = (1530 - w) // 2
        y = 40

        if "bold" not in font.getname()[1].lower():
            draw.text((x+1, y+1), title_text, fill=(180, 40, 40), font=font)
        draw.text((x, y), title_text, fill=(220, 70, 70), font=font)

        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=1530, height=790)

        # --- First row of cards ---
        img4=Image.open("newimages/student.png")
        img4=img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        b1=Button(bg_img,image=self.photoimg4,command=self.open_student_details,cursor="hand2")
        b1.place(x=200,y=140,width=220,height=220)
        b1_1=Button(bg_img,text="Student Details",command=self.open_student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=200,y=340,width=220,height=40)

        img5=Image.open("newimages/face.png")
        img5=img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        b1=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face)
        b1.place(x=500,y=140,width=220,height=220)
        b1_1=Button(bg_img,text="Face Detector",cursor="hand2",command=self.face,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=500,y=340,width=220,height=40)

        img6=Image.open(r"newimages/attendence.png")
        img6=img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        b1=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b1.place(x=800,y=140,width=220,height=220)
        b1_1=Button(bg_img,text="Attendance",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=800,y=340,width=220,height=40)

        img7=Image.open("newimages/help.png")
        img7=img7.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        b1=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.help_data)
        b1.place(x=1100,y=140,width=220,height=220)
        b1_1=Button(bg_img,text="Help Desk",cursor="hand2",command=self.help_data,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=1100,y=340,width=220,height=40)

        row_gap = 30

        # --- Second row of cards ---
        img8=Image.open("newimages/train data.png")
        img8=img8.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        b1=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b1.place(x=200,y=420+row_gap,width=220,height=220)
        b1_1=Button(bg_img,text="Train Data",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=200,y=620+row_gap,width=220,height=40)

        img9=Image.open("newimages/photo.png")
        img9=img9.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b1.place(x=500,y=420+row_gap,width=220,height=220)
        b1_1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=500,y=620+row_gap,width=220,height=40)

        img10=Image.open("newimages/developer.png")
        img10=img10.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        b1=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.developer_data)
        b1.place(x=800,y=420+row_gap,width=220,height=220)
        b1_1=Button(bg_img,text="Developer",cursor="hand2",command=self.developer_data,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=800,y=620+row_gap,width=220,height=40)

        img11=Image.open("newimages/exit.png")
        img11=img11.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        b1=Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.iExit)
        b1.place(x=1100,y=420+row_gap,width=220,height=220)
        b1_1=Button(bg_img,text="Exit",cursor="hand2",command=self.iExit,font=("times new roman",15,"bold"),bg="white",fg="navy")
        b1_1.place(x=1100,y=620+row_gap,width=220,height=40)

    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure you want to exit",parent=self.root)
        if self.iExit>0:
            self.root.destroy()
        else:
            return

    def open_student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window) # type: ignore

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def face(self):
        self.new_window=Toplevel(self.root)
        self.app=FaceApp(self.new_window)  # type: ignore

    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)

    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)

    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=HelpDesk(self.new_window)

if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()