"main.py will start the app"
"GPACalulatorApp.py will build the GUI"
"logic.py deals with the actioons like add, remove and calculate"

from GPACalculatorApp import create_app

def main():
    root = create_app()
    root.mainloop()

if __name__ == "__main__":
    main()