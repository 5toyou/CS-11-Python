import tkinter as tk
from tkinter import ttk
from domain.service import LicenseService


class LicenseGUI:

    def __init__(self, root: tk.Tk, service: LicenseService) -> None:
        self._root = root
        self._service = service
        self._status_var = tk.StringVar(value="Готово до роботи")

        self._root.title("Облік ліцензій")
        self._build_widgets()

    def _build_widgets(self) -> None:
        frame = ttk.Frame(self._root, padding=12)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="ID ліцензії:").grid(row=0, column=0, sticky="w", pady=4)
        self._id_entry = ttk.Entry(frame, width=32)
        self._id_entry.grid(row=0, column=1, pady=4)

        ttk.Label(frame, text="Власник:").grid(row=1, column=0, sticky="w", pady=4)
        self._holder_entry = ttk.Entry(frame, width=32)
        self._holder_entry.grid(row=1, column=1, pady=4)

        ttk.Label(frame, text="Діє до (РРРР-ММ-ДД):").grid(row=2, column=0, sticky="w", pady=4)
        self._date_entry = ttk.Entry(frame, width=32)
        self._date_entry.grid(row=2, column=1, pady=4)

        btns = ttk.Frame(frame)
        btns.grid(row=3, column=0, columnspan=2, pady=8)

        ttk.Button(btns, text="Перевірити", command=self._on_validate).pack(side="left", padx=4)
        ttk.Button(btns, text="Відкликати", command=self._on_revoke).pack(side="left", padx=4)

        status_bar = ttk.Label(
            self._root,
            textvariable=self._status_var,
            relief="sunken",
            anchor="w",
            padding=(8, 4),
        )
        status_bar.pack(side="bottom", fill="x")

    def _set_status(self, text: str) -> None:
        self._status_var.set(text)

    def _on_validate(self) -> None:
        lic_id = self._id_entry.get().strip()
        if not lic_id:
            self._set_status("Помилка: введіть ID ліцензії.")
            return
        self._set_status("Виконується перевірка...")
        try:
            result = self._service.validate_license(lic_id)
            self._set_status(f"[{result.status.value.upper()}] {result.message}")
        except Exception as exc:
            self._set_status(f"Помилка перевірки: {exc}")

    def _on_revoke(self) -> None:
        lic_id = self._id_entry.get().strip()
        if not lic_id:
            self._set_status("Помилка: введіть ID ліцензії.")
            return
        self._set_status("Виконується відкликання...")
        try:
            result = self._service.revoke_license(lic_id)
            self._set_status(f"[{result.status.value.upper()}] {result.message}")
        except Exception as exc:
            self._set_status(f"Помилка відкликання: {exc}")
