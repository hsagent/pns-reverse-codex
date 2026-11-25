from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QBrush, QColor, QImage, QMouseEvent, QPen, QPixmap
from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QGraphicsRectItem,
    QGraphicsScene,
    QGraphicsView,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)


class CropGraphicsView(QGraphicsView):
    selection_changed = Signal(object)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setBackgroundBrush(QBrush(QColor("#20242b")))
        self.setMinimumSize(760, 520)
        self._image = QImage()
        self._origin: QPointF | None = None
        self._selection = QRectF()
        self._selection_item: QGraphicsRectItem | None = None

    @property
    def selection(self) -> QRectF:
        return QRectF(self._selection)

    def set_image(self, image: QImage) -> None:
        if image.isNull():
            raise ValueError("Screenshot image is empty")
        self._image = image.copy()
        self.scene().clear()
        self.scene().addPixmap(QPixmap.fromImage(self._image))
        self.scene().setSceneRect(QRectF(self._image.rect()))
        self._selection_item = self.scene().addRect(
            QRectF(),
            QPen(QColor("#39ff66"), 3),
            QBrush(QColor(57, 255, 102, 35)),
        )
        self._selection_item.setZValue(1000)
        self._selection = QRectF()
        self.fitInView(self.scene().sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def set_selection(self, rectangle: QRectF) -> None:
        if self._image.isNull():
            raise ValueError("Load a screenshot before selecting a tile")
        bounds = QRectF(self._image.rect())
        selected = rectangle.normalized().intersected(bounds)
        self._selection = selected
        if self._selection_item is not None:
            self._selection_item.setRect(selected)
        self.selection_changed.emit(QRectF(selected))

    def cropped_image(self) -> QImage:
        if self._image.isNull() or self._selection.width() < 2 or self._selection.height() < 2:
            return QImage()
        rectangle = self._selection.toAlignedRect().intersected(self._image.rect())
        return self._image.copy(rectangle)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton and not self._image.isNull():
            self._origin = self.mapToScene(event.position().toPoint())
            self.set_selection(QRectF(self._origin, self._origin))
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._origin is not None:
            self.set_selection(QRectF(self._origin, self.mapToScene(event.position().toPoint())))
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton and self._origin is not None:
            self.set_selection(QRectF(self._origin, self.mapToScene(event.position().toPoint())))
            self._origin = None
            event.accept()
            return
        super().mouseReleaseEvent(event)


class TileCropDialog(QDialog):
    icon_saved = Signal(int, str)

    def __init__(self, assets_dir: Path, parent=None) -> None:
        super().__init__(parent)
        self.assets_dir = Path(assets_dir)
        self.setWindowTitle("Matching Master — нарезка иконок 1–16")
        self.resize(1100, 760)
        root = QVBoxLayout(self)

        controls = QHBoxLayout()
        open_button = QPushButton("Открыть скриншот")
        open_button.clicked.connect(self.open_screenshot)
        controls.addWidget(open_button)
        controls.addWidget(QLabel("configId:"))
        self.config_spin = QSpinBox()
        self.config_spin.setRange(1, 16)
        self.config_spin.valueChanged.connect(self._refresh_existing_status)
        controls.addWidget(self.config_spin)
        self.save_button = QPushButton("Сохранить выделение")
        self.save_button.setEnabled(False)
        self.save_button.clicked.connect(self.save_selected)
        controls.addWidget(self.save_button)
        controls.addStretch(1)
        root.addLayout(controls)

        self.view = CropGraphicsView()
        self.view.selection_changed.connect(self._selection_changed)
        root.addWidget(self.view, stretch=1)

        footer = QHBoxLayout()
        self.preview = QLabel("Preview")
        self.preview.setFixedSize(136, 156)
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setStyleSheet("border: 1px solid #4a515d; background: #20242b;")
        footer.addWidget(self.preview)
        self.status = QLabel("Откройте скриншот и выделите одну плитку мышью.")
        self.status.setWordWrap(True)
        footer.addWidget(self.status, stretch=1)
        close_button = QPushButton("Закрыть")
        close_button.clicked.connect(self.accept)
        footer.addWidget(close_button)
        root.addLayout(footer)
        self._refresh_existing_status()

    def open_screenshot(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть скриншот Matching Master",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)",
        )
        if path:
            self.open_image(Path(path))

    def open_image(self, path: Path) -> None:
        image = QImage(str(path))
        if image.isNull():
            raise ValueError(f"Не удалось открыть изображение: {path}")
        self.view.set_image(image)
        self.preview.clear()
        self.save_button.setEnabled(False)
        self.status.setText(f"Скриншот: {path.name}. Выделите плитку configId={self.config_spin.value()}.")

    def save_selected(self) -> Path:
        image = self.view.cropped_image()
        if image.isNull():
            raise ValueError("Сначала выделите плитку на скриншоте")
        self.assets_dir.mkdir(parents=True, exist_ok=True)
        config_id = self.config_spin.value()
        destination = self.assets_dir / f"{config_id:02d}.png"
        temporary = destination.with_suffix(".tmp.png")
        if not image.save(str(temporary), "PNG"):
            raise OSError(f"Не удалось сохранить PNG: {temporary}")
        temporary.replace(destination)
        self.icon_saved.emit(config_id, str(destination))
        self.status.setText(f"Сохранено: {destination.name} ({image.width()}×{image.height()})")
        if config_id < 16:
            self.config_spin.setValue(config_id + 1)
        return destination

    def _selection_changed(self, _rectangle: QRectF) -> None:
        image = self.view.cropped_image()
        enabled = not image.isNull() and image.width() >= 10 and image.height() >= 10
        self.save_button.setEnabled(enabled)
        if enabled:
            pixmap = QPixmap.fromImage(image).scaled(
                self.preview.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.preview.setPixmap(pixmap)
            self.status.setText(
                f"Выделение {image.width()}×{image.height()}; configId={self.config_spin.value()}"
            )

    def _refresh_existing_status(self) -> None:
        destination = self.assets_dir / f"{self.config_spin.value():02d}.png"
        if destination.exists():
            self.status.setText(f"{destination.name} уже существует; новое сохранение заменит его.")
