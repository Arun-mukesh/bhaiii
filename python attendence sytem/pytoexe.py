import cx_Freeze
import sys
import os

base = None
if sys.platform == "win32":
    base = "Win32GUI"

# Set TCL/TK paths if using Tkinter (update if paths are different)
os.environ['TCL_LIBRARY'] = r"C:\Users\krish\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ['TK_LIBRARY'] = r"C:\Users\krish\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

executables = [
    cx_Freeze.Executable(
        "login.py",   # put the actual main file name here if different
        base=base,
        icon="face.ico"  # Remove this line if face.ico not present
    )
]

cx_Freeze.setup(
    name="FaceRecognitionAttendanceSystem",
    version="1.0",
    description="Face Recognition Attendance System | By Klubkonnect Team",
    options={
        "build_exe": {
            "packages": [
                "tkinter", "os", "cv2", "mysql.connector", "PIL"
            ],
            "include_files": [
                "face.ico",
                "tcl86t.dll",
                "tk86t.dll",
                "pic",
                "data",
                "classifier.xml",
                "haarcascade_frontalface_default.xml"
                "attendance_report",
                "database"
                # Add other folders/files here if used at runtime (for example: attendance_report, database)
            ],
            # Optionally, exclude unneeded modules to reduce size
            "excludes": ["test", "unittest"]
        }
    },
    executables=executables
)