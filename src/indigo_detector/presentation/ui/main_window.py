from PySide6.QtWidgets import (QApplication, QMainWindow, QFrame, QLabel, 
                QPushButton, QFileDialog, QHBoxLayout, QSizePolicy, QSpacerItem)
from PySide6.QtCore import Qt
from indigo_detector.presentation.views.ui_main import Ui_MainWindow
from indigo_detector.services.image_processor import ImageProcessor
import logging
import sys
import os

logging.basicConfig(
    level=logging.INFO
    )


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.folder_path = "/Users/oleg/Desktop/hackaton/indigo_detector/images/"
        self.current_model = "YOLO11l"

        self._btns_connect()
        self._cbox_models_fill()

        self.file_list = {} # id: path
        self.current_image_processor: ImageProcessor = None

    def _btns_connect(self) -> None:
        self.btn_load_files.clicked.connect(self.load_files)
        self.btn_select_folder.clicked.connect(self.select_folder)
        self.btn_save.clicked.connect(self._on_save_data)
        self.btn_show.clicked.connect(self._on_show_data)

    def _on_show_data(self) -> None:
        self.current_image = self.current_image_processor.draw_polygons()
        self.display_image(self.current_image)
    
    def show_detection_data(self) -> None:
        self.label_objects.setText(f"Объекты: {self.current_image_processor.detection_data["objects_count"]}")

    def _on_save_data(self) -> None:
        self.current_image_processor.save_data_to_json()

    def _cbox_models_fill(self) -> None:
        self.cbox_models.addItems([
            "YOLO11l",
            "YOLO11l (DOTAv2)",
            "Indigo Custom"
        ])
        self.cbox_models.currentTextChanged.connect(self._on_model_changed)

    def _on_model_changed(self, value) -> None:
        # self.current_image_processor.select_model(value)
        self.current_model = value
        logging.info(value)

    def analyze_file(self, file_id) -> None:
        file_path = self.file_list[file_id]
        self.current_image_processor = ImageProcessor(file_path, self.current_model)
        self.current_image = self.current_image_processor.load_image()
        self.display_image(self.get_analyze(self.current_image))
        self.show_detection_data()

    def get_analyze(self, image):
        yolo_image = self.current_image_processor.process_with_yolo(image)
        return yolo_image

    def display_image(self, image) -> None:
        pixmap = self.current_image_processor.cv_to_qt(image)
        if pixmap:
            scaled_pixmap = pixmap.scaled(
                self.image_frame.width() - 20,
                self.image_frame.height() - 20,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.image_label.setPixmap(scaled_pixmap)


    def clear_files_area(self) -> None:
        while self.verticalLayout_2.count():
            child = self.verticalLayout_2.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    def load_files(self) -> None:
        if self.folder_path == "":
            logging.info("Папка не выбрана")
            return
        files = self.get_files_from_dir()
        self.clear_files_area()

        file_id = 0
        for file in files:
            filename = file.split('/')[-1]
            if len(filename) > 10:
                filename = filename[:10] + "..."

            frame = QFrame(self.scrollAreaFiles)
            horizontalLayout_frame = QHBoxLayout(frame)

            label_name = QLabel(frame)
            label_name.setText(f"{filename}")

            name = f"btn_analyze_{file_id}"
            setattr(self, f"btn_analyze_{file_id}", QPushButton(frame))
            btn_analyze = getattr(self, name)
            btn_analyze.setText("Анализ")
            btn_analyze.setObjectName(f"analyze_{file_id}")

            horizontalLayout_frame.addWidget(label_name)
            horizontalLayout_frame.addWidget(btn_analyze)
            self.verticalLayout_2.addWidget(frame)
            btn_analyze.clicked.connect(
                lambda checked, f_id = file_id: self.analyze_file(f_id)
            )
            self.file_list[file_id] = file
            file_id += 1
        self.verticalLayout_2.addItem(QSpacerItem(20, 310, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

    def get_files_from_dir(self) -> list:
        files = []
        for file in os.listdir(self.folder_path):
            file_lower = file.lower()
            if file_lower.endswith('.tif') or file_lower.endswith('.jpg') or file_lower.endswith('.png'):
                files.append(os.path.join(self.folder_path, file))
        return files

    def select_folder(self) -> None:
        folder_path = QFileDialog.getExistingDirectory(
            self,
            "Выберите папку",
            "",  # начальная директория (пустая = текущая)
            QFileDialog.ShowDirsOnly | QFileDialog.DontResolveSymlinks
        )
        
        if folder_path:
            self.folder_path = folder_path
            logging.info(f"selects: {folder_path}")



def start_app() -> None:
    logging.info("Start application")
    app = QApplication()
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
