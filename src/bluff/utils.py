import os

def clear_screen() -> None:
    try:
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
    except Exception:
        print("\n" * 50)

def pause(msg: str = "Press ENTER to continue...") -> None:
    try:
        input(msg)
    except EOFError:
        pass
