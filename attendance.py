from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import cv2
import mysql.connector
import os
from tkinter import filedialog
import csv

mydata=[]

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance Management System")

        # ======= Variables =======
        self.var_att_id = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_attendance = StringVar()

        # ======= Title =======
        title = Label(self.root, text="Attendance Management", font=("Helvetica", 35, "bold"), bg="white", fg="navy")
        title.pack(side=TOP, fill=X)

        # ======= Main Frame =======
        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        main_frame.place(x=10, y=70, width=1500, height=700)

        # ======= Left Frame =======
        left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Attendance Details", font=("Helvetica", 12, "bold"), bg="white")
        left_frame.place(x=10, y=10, width=700, height=680)

        # --- Labels and Entries ---
        labels = ["Attendance ID:",  "Name:", "Department:", "Time:", "Date:", "Attendance Status:"]
        vars = [self.var_att_id, self.var_id, self.var_name, self.var_dep, self.var_time, self.var_date, self.var_attendance]

        for i in range(len(labels)):
            lbl = Label(left_frame, text=labels[i], font=("Helvetica", 12, "bold"), bg="white")
            lbl.grid(row=i, column=0, padx=10, pady=10, sticky=W)
            if labels[i] == "Attendance Status:":
                combo = ttk.Combobox(left_frame, textvariable=vars[i], font=("Helvetica", 12), state="readonly", width=22)
                combo["values"] = ("Present", "Absent")
                combo.set("Select Status")
                combo.grid(row=i, column=1, padx=10, pady=10, sticky=W)
            else:
                entry = Entry(left_frame, textvariable=vars[i], font=("Helvetica", 12), width=22, relief=RIDGE, bd=2)
                entry.grid(row=i, column=1, padx=10, pady=10, sticky=W)

        # --- Buttons ---
        btn_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=450, width=670, height=60)

        # Use a background color similar to the main page background
        main_bg_color = "#e6eaf3"  # Adjust this hex code to match your main page background

        # Swap background and foreground colors
        button_params = {
            "font": ("Helvetica", 12, "bold"),
            "bg": "navy",                # swapped: now navy background
            "fg": main_bg_color,         # swapped: now light text
            "width": 15,
            "activebackground": "navy",
            "activeforeground": main_bg_color,
            "bd": 0,
            "highlightthickness": 0
        }

        btn_import = Button(btn_frame, text="Import CSV", command=self.importCSV, **button_params)
        btn_import.grid(row=0, column=0, padx=5, pady=10)
        btn_export = Button(btn_frame, text="Export CSV", command=self.exportCsv, **button_params)
        btn_export.grid(row=0, column=1, padx=5, pady=10)
        btn_update = Button(btn_frame, text="Update", command=self.update_data, **button_params)
        btn_update.grid(row=0, column=2, padx=5, pady=10)
        btn_reset = Button(btn_frame, text="Reset", command=self.reset_data, **button_params)
        btn_reset.grid(row=0, column=3, padx=5, pady=10)

        # ======= Right Frame =======
        right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Attendance Records", font=("Helvetica", 12, "bold"), bg="white")
        right_frame.place(x=720, y=10, width=760, height=680)

        # --- Table ---
        table_frame = Frame(right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=10, y=10, width=735, height=640)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=("att_id","name", "department", "time", "date", "attendance"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        self.attendance_table.heading("att_id", text="Attendance ID")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("department", text="Department")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("attendance", text="Attendance")
        self.attendance_table["show"] = "headings"

        self.attendance_table.column("att_id", width=150)
        self.attendance_table.column("name", width=150)
        self.attendance_table.column("department", width=100)
        self.attendance_table.column("time", width=100)
        self.attendance_table.column("date", width=100)
        self.attendance_table.column("attendance", width=100)

        self.attendance_table.pack(fill=BOTH, expand=1)

        self.attendance_table.bind("<ButtonRelease-1>",self.get_cursor)


    # Fetch data into table
    def fetchData(self, rows):
        self.attendance_table.delete(*self.attendance_table.get_children())  # Corrected
        for i in rows:
            self.attendance_table.insert("", END, values=i)

    # Import CSV
    def importCSV(self):
        global mydata
        mydata.clear()
        mydata.clear()  # Optional: clear previous data
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",
                                     filetypes=(("CSV File","*.csv"),("All File","*.*")), parent=self.root)
        if fln:
            with open(fln, newline='') as myfile:  # safer for Windows
                csvread = csv.reader(myfile, delimiter=",")
                for i in csvread:
                    mydata.append(i)
                self.fetchData(mydata)
    

    # Export CSV
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data", "No Data found to export",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV",
                                     filetypes=(("CSV File","*.csv"),("All File","*.*")), parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to"+os.path.basename(fln)+ " successfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    #get cursor
    def get_cursor(self,event=""):
        cursor_row=self.attendance_table.focus()
        content=self.attendance_table.item(cursor_row)
        rows=content['values']
        if rows:
            self.var_att_id.set(rows[0])
            self.var_id.set(rows[1])
            self.var_name.set(rows[2])
            self.var_dep.set(rows[3])
            self.var_time.set(rows[4])
            self.var_date.set(rows[5])
            self.var_attendance.set(rows[6])

    
    #update data
    def update_data(self):
        selected = self.attendance_table.focus()  # get selected row
        if not selected:
            messagebox.showerror("Error", "Please select a row to update", parent=self.root)
            return

        # Get updated values from the input fields
        updated_values = (
            self.var_att_id.get(),
            self.var_id.get(),
            self.var_name.get(),
            self.var_dep.get(),
            self.var_time.get(),
            self.var_date.get(),
            self.var_attendance.get()
        )

        # Update the Treeview row
        self.attendance_table.item(selected, values=updated_values)

        # Optional: update the mydata list to match
        index = self.attendance_table.index(selected)
        mydata[index] = list(updated_values)

        messagebox.showinfo("Success", "Record updated successfully", parent=self.root)

    #reset data
    def reset_data(self):
        self.var_att_id.set("")
        self.var_id.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance.set("Select Status")




if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()