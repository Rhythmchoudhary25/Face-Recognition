from tkinter import *
from PIL import Image, ImageTk
import cv2
import threading
import os
import mysql.connector
from datetime import datetime

class FaceApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Background image
        bg_img = Image.open("newimages/background.png")  # Replace with your bg image
        bg_img = bg_img.resize((1530, 790), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)
        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, width=1530, height=790)

        

        # Start & Stop buttons
        self.start_btn = Button(self.root, text="Start Recognition", font=("times new roman", 20, "bold"),
                                bg="darkblue", fg="white", cursor="hand2", command=self.start_recognition_thread)
        self.start_btn.place(x=500, y=700, width=250, height=50)

        self.stop_btn = Button(self.root, text="Stop Recognition", font=("times new roman", 20, "bold"),
                               bg="red", fg="white", cursor="hand2", command=self.stop_recognition)
        self.stop_btn.place(x=800, y=700, width=250, height=50)

        # Camera label
        self.camera_label = Label(self.root)
        self.camera_label.place(x=400, y=150, width=720, height=540)

        # Face recognition variables
        self.recognizing = False
        self.video_cap = None
        self.marked_ids = set()  # Track attendance
        self.attendance_file = os.path.expanduser("attendance.csv")

        # Training image size
        self.train_width = 480
        self.train_height = 480
        self.conf_threshold = 120

        # Load classifier
        self.classifier_path = "classifier\classifier.xml"
        if not os.path.exists(self.classifier_path):
            print(f"Classifier file not found: {self.classifier_path}")
            return
        self.clf = cv2.face.LBPHFaceRecognizer_create()
        self.clf.read(self.classifier_path)
        print("Classifier loaded successfully")

        # Haar cascade
        self.face_cascade = cv2.CascadeClassifier(
            "haarcascade_frontalface_default.xml"
        )

    def start_recognition_thread(self):
        if not self.recognizing:
            self.recognizing = True
            threading.Thread(target=self.face_recognition).start()
            print("Face Recognition thread started")

    def stop_recognition(self):
        self.recognizing = False
        if self.video_cap:
            self.video_cap.release()
        print("Face Recognition stopped")

    def mark_attendance(self, student_id, name, dep):
        if student_id in self.marked_ids:
            return
        try:
            with open(self.attendance_file, "a", newline="\n") as f:
                now = datetime.now()
                date_str = now.strftime("%d/%m/%Y")
                time_str = now.strftime("%H:%M:%S")
                f.writelines(f"{student_id},{name},{dep},{time_str},{date_str},Present\n")
            self.marked_ids.add(student_id)
            print(f"Attendance marked for {name} ({student_id})")
        except Exception as e:
            print(f"Error marking attendance: {e}")

    def face_recognition(self):
        self.video_cap = cv2.VideoCapture(0)
        self.video_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.video_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        while self.recognizing:
            ret, frame = self.video_cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 5)

            for (x, y, w, h) in faces:
                face_resized = cv2.resize(gray[y:y+h, x:x+w], (self.train_width, self.train_height))
                student_id, predict = self.clf.predict(face_resized)
                confidence = int(100 * (1 - predict / 300))
                name = "Unknown"
                dep = "N/A"

                if predict < self.conf_threshold:
                    try:
                        conn = mysql.connector.connect(
                            host="localhost", user="root", password="#28March2003", database="face_recognizer"
                        )
                        cursor = conn.cursor()
                        cursor.execute(f"SELECT Name, dep FROM student WHERE Student_id={student_id}")
                        result = cursor.fetchone()
                        if result:
                            name, dep = result
                        conn.close()
                    except Exception as e:
                        print("DB Error:", e)

                    self.mark_attendance(student_id, name, dep)

                # Draw rectangle & put text
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                cv2.putText(frame, f"Name: {name}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 2)
                cv2.putText(frame, f"Dept: {dep}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 2)

            img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img_pil = Image.fromarray(img_rgb)
            img_pil = img_pil.resize((720, 540))
            imgtk = ImageTk.PhotoImage(img_pil)
            self.camera_label.imgtk = imgtk
            self.camera_label.configure(image=imgtk)

        self.video_cap.release()
        self.camera_label.configure(image='')
        print("Camera released")


if __name__ == "__main__":
    root = Tk()
    app = FaceApp(root)
    root.mainloop()