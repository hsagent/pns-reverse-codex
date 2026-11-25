"""Standalone diagnostic window; capture starts only from its explicit button."""

from __future__ import annotations

from PySide6.QtWidgets import QApplication

from .ui.block_stacker_window import BlockStackerWindow


def main() -> int:
    application = QApplication([])
    window = BlockStackerWindow()
    window.show()
    return application.exec()


if __name__ == "__main__":
    raise SystemExit(main())
