import cx_Freeze, sys

base = None

if sys.platform == 'win32':
    base = "Win32GUI"

executables = [cx_Freeze.Executable("program.py", base=base, icon="logo.ico")]

cx_Freeze.setup(name="Password Generator",options={"build_exe": {"packages": ["tkinter"], "include_files": ["logo.png", "logo.ico",]}},version="1.0",description="Checks password strength and generates password",executables=executables)