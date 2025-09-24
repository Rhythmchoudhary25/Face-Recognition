from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import os
import threading

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Background image
        imga = Image.open("newimages/background.png")  # Use the generated bg image
        imga = imga.resize((1530, 790), Image.Resampling.LANCZOS)
        self.photoimga = ImageTk.PhotoImage(imga)
        bg_lbl = Label(self.root, image=self.photoimga)
        bg_lbl.place(x=0, y=0, width=1530, height=790)

        # Title label
        title_lbl = Label(self.root, text="Train Data Set", font=("times new roman", 35, "bold"), bg="white", fg="navy")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Train Data button
        main_bg_color = "#e6eaf3"  # Use the same color as your main background if different
        dark_blue = "#1a237e"      # Dark blue color for text

        self.train_btn = Button(
            self.root,
            text="Train Data",
            font=("times new roman", 30, "bold"),
            bg="white",
            fg=dark_blue,  # Set text color to dark blue
            activebackground="white",
            activeforeground=dark_blue,
            command=self.start_training_thread
        )
        self.train_btn.place(anchor="center", x=1530//2, y=790//2, width=300, height=70)

        # Progress label
        self.progress_lbl = Label(self.root, text="", font=("times new roman", 20), bg="white", fg="green")
        self.progress_lbl.place(anchor="n", x=1530//2, y=(790//2)+60)

    def start_training_thread(self):
        self.train_btn.config(state=DISABLED)
        threading.Thread(target=self.train_classifier).start()

    def train_classifier(self):
        data_dir = "data"
        save_path = "classifier"
        os.makedirs(save_path, exist_ok=True)
        classifier_file = os.path.join(save_path, "classifier.xml")

        path = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith(".jpg")]

        faces = []
        ids = []

        cv2.namedWindow("Training In Progress", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Training In Progress", 400, 400)

        total_images = len(path)

        for idx, image in enumerate(path, start=1):
            try:
                img = Image.open(image).convert('L')
                img_np = np.array(img, 'uint8')
                id = int(os.path.split(image)[-1].split('.')[1])  # Extract ID

                faces.append(img_np)
                ids.append(id)

                # Draw rectangle to simulate real effect
                h, w = img_np.shape
                img_color = cv2.cvtColor(img_np, cv2.COLOR_GRAY2BGR)
                cv2.rectangle(img_color, (10, 10), (w-10, h-10), (0, 255, 0), 2)

                cv2.imshow("Training In Progress", img_color)
                cv2.waitKey(50)

                self.progress_lbl.config(text=f"Processing image {idx} of {total_images}")
                self.root.update()

            except Exception as e:
                print(f"Skipping {image}: {e}")
                continue

        cv2.destroyAllWindows()

        if len(faces) == 0:
            messagebox.showerror("Error", "No training data found!", parent=self.root)
            self.train_btn.config(state=NORMAL)
            self.progress_lbl.config(text="")
            return

        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write(classifier_file)

        self.progress_lbl.config(text="")
        self.train_btn.config(state=NORMAL)
        messagebox.showinfo("Result", f"Training completed!\nClassifier saved at:\n{classifier_file}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()