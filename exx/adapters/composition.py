from datetime import date
from pathlib import Path
import tkinter as tk
from adapters.text_file_repo import TextFileLicenseRepository
from adapters.tkinter_gui import LicenseGUI
from domain.service import LicenseService


class SystemClock:
    def today(self) -> date:
        return date.today()


def build_app(data_file: Path = Path("data/licenses.txt")) -> tuple[tk.Tk, LicenseGUI]:
    repo = TextFileLicenseRepository(data_file)
    clock = SystemClock()
    service = LicenseService(repository=repo, clock=clock)

    root = tk.Tk()
    gui = LicenseGUI(root=root, service=service)
    return root, gui


if __name__ == "__main__":
    app_root, _ = build_app()
    app_root.mainloop()
