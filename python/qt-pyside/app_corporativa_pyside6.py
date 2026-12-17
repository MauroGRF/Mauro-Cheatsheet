# -*- coding: utf-8 -*-
"""
Aplicación PySide6 generada automáticamente con QtFlow Studio
Proyecto: App_Corporativa_PySide6
"""

import sys
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QStackedWidget,
    QVBoxLayout, QHBoxLayout, QGridLayout, QSpacerItem, QSizePolicy,
    QPushButton, QLabel, QLineEdit, QTextEdit, QComboBox,
    QCheckBox, QRadioButton, QSlider, QProgressBar,
    QTableWidget, QTableWidgetItem, QListWidget, QFrame, QGroupBox
)


APP_STYLESHEET = """
/* ==========================================================
   Hoja de Estilos QSS Generada por QtFlow Studio
   Proyecto: App_Corporativa_PySide6
   ========================================================== */

/* --- Ventana: LoginWindow --- */
QMainWindow#LoginWindow {
    background-color: #0f172a;
}

QFrame#card_login {
    background-color: #1e293b;
    color: #f8fafc;
    border-radius: 16px;
    border: 1px solid #334155;
    font-size: 13px;
}

QLabel#lbl_brand {
    color: #38bdf8;
    font-size: 22px;
    font-weight: bold;
}

QLabel#lbl_subtitle {
    color: #94a3b8;
    font-size: 12px;
}

QLabel#lbl_user {
    color: #cbd5e1;
    font-size: 12px;
    font-weight: bold;
}

QLineEdit#input_email {
    background-color: #0f172a;
    color: #f8fafc;
    border-radius: 8px;
    border: 1px solid #334155;
    font-size: 13px;
}

QLabel#lbl_pass {
    color: #cbd5e1;
    font-size: 12px;
    font-weight: bold;
}

QLineEdit#input_password {
    background-color: #0f172a;
    color: #f8fafc;
    border-radius: 8px;
    border: 1px solid #334155;
    font-size: 13px;
}

QCheckBox#chk_remember {
    color: #94a3b8;
    border-radius: 4px;
    font-size: 12px;
}

QPushButton#btn_ingresar {
    background-color: #2563eb;
    color: #ffffff;
    border-radius: 10px;
    border: none;
    font-size: 14px;
    font-weight: bold;
}
QPushButton#btn_ingresar:hover {
    background-color: #3b82f6;
}

QPushButton#btn_soporte {
    color: #94a3b8;
    border-radius: 8px;
    border: 1px solid #334155;
    font-size: 12px;
}
QPushButton#btn_soporte:hover {
    background-color: #334155;
}

/* --- Ventana: DashboardWindow --- */
QMainWindow#DashboardWindow {
    background-color: #0b1120;
}

QFrame#frame_sidebar {
    background-color: #111827;
    color: #f8fafc;
    border: 1px solid #1f2937;
    font-size: 13px;
}

QLabel#lbl_dash_brand {
    color: #38bdf8;
    font-size: 17px;
    font-weight: bold;
}

QPushButton#btn_open_settings {
    background-color: #1f2937;
    color: #e2e8f0;
    border-radius: 8px;
    border: 1px solid #374151;
    font-size: 12px;
    font-weight: bold;
}
QPushButton#btn_open_settings:hover {
    background-color: #374151;
}

QPushButton#btn_logout {
    background-color: #7f1d1d;
    color: #fecaca;
    border-radius: 8px;
    border: 1px solid #991b1b;
    font-size: 12px;
    font-weight: bold;
}
QPushButton#btn_logout:hover {
    background-color: #991b1b;
}

QLabel#lbl_welcome {
    color: #f8fafc;
    font-size: 20px;
    font-weight: bold;
}

QFrame#card_cpu {
    background-color: #1e293b;
    color: #f8fafc;
    border-radius: 12px;
    border: 1px solid #334155;
    font-size: 13px;
}

QLabel#lbl_cpu_title {
    color: #94a3b8;
    font-size: 12px;
    font-weight: bold;
}

QProgressBar#bar_cpu {
    background-color: #0f172a;
    color: #10b981;
    border-radius: 8px;
    border: 1px solid #334155;
    font-size: 11px;
    font-weight: bold;
}

QFrame#card_mem {
    background-color: #1e293b;
    color: #f8fafc;
    border-radius: 12px;
    border: 1px solid #334155;
    font-size: 13px;
}

QLabel#lbl_mem_title {
    color: #94a3b8;
    font-size: 12px;
    font-weight: bold;
}

QProgressBar#bar_ram {
    background-color: #0f172a;
    color: #3b82f6;
    border-radius: 8px;
    border: 1px solid #334155;
    font-size: 11px;
    font-weight: bold;
}

QTableWidget#tbl_nodes {
    background-color: #0f172a;
    color: #e2e8f0;
    border-radius: 12px;
    border: 1px solid #334155;
    font-size: 12px;
}

/* --- Ventana: SettingsDialog --- */
QDialog#SettingsDialog {
    background-color: #161b22;
}

QLabel#lbl_set_header {
    color: #f8fafc;
    font-size: 16px;
    font-weight: bold;
}

QLineEdit#inp_endpoint {
    background-color: #0d1117;
    color: #38bdf8;
    border-radius: 8px;
    border: 1px solid #30363d;
    font-size: 13px;
}

QComboBox#cmb_region {
    background-color: #0d1117;
    color: #f8fafc;
    border-radius: 8px;
    border: 1px solid #30363d;
    font-size: 13px;
}

QCheckBox#chk_tls {
    color: #cbd5e1;
    border-radius: 4px;
    font-size: 13px;
}

QPushButton#btn_guardar_ajustes {
    background-color: #10b981;
    color: #ffffff;
    border-radius: 8px;
    border: none;
    font-size: 13px;
    font-weight: bold;
}
QPushButton#btn_guardar_ajustes:hover {
    background-color: #059669;
}

QPushButton#btn_cancelar {
    background-color: #21262d;
    color: #cbd5e1;
    border-radius: 8px;
    border: 1px solid #30363d;
    font-size: 13px;
}
QPushButton#btn_cancelar:hover {
    background-color: #30363d;
}
"""


class LoginWindow(QWidget):
    """Pantalla: Acceso al Sistema — PySide6"""
    navigate_requested = Signal(str, str)  # (target_screen_name, mode)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("LoginWindow")
        self.setWindowTitle("Acceso al Sistema — PySide6")
        self.resize(440, 500)
        self._setup_ui()

    def _setup_ui(self):
        # QFrame: card_login
        self.card_login = QFrame(self)
        self.card_login.setObjectName("card_login")
        self.card_login.setGeometry(35, 30, 370, 430)

        # QLabel: lbl_brand
        self.lbl_brand = QLabel(self)
        self.lbl_brand.setObjectName("lbl_brand")
        self.lbl_brand.setGeometry(70, 55, 300, 36)
        self.lbl_brand.setText("NexusCloud Desktop")

        # QLabel: lbl_subtitle
        self.lbl_subtitle = QLabel(self)
        self.lbl_subtitle.setObjectName("lbl_subtitle")
        self.lbl_subtitle.setGeometry(70, 92, 300, 24)
        self.lbl_subtitle.setText("Inicia sesión para gestionar tus nodos")

        # QLabel: lbl_user
        self.lbl_user = QLabel(self)
        self.lbl_user.setObjectName("lbl_user")
        self.lbl_user.setGeometry(70, 140, 200, 22)
        self.lbl_user.setText("Correo electrónico")

        # QLineEdit: input_email
        self.input_email = QLineEdit(self)
        self.input_email.setObjectName("input_email")
        self.input_email.setGeometry(70, 165, 300, 40)
        self.input_email.setText("admin@nexuscloud.io")
        self.input_email.setPlaceholderText("usuario@dominio.com")

        # QLabel: lbl_pass
        self.lbl_pass = QLabel(self)
        self.lbl_pass.setObjectName("lbl_pass")
        self.lbl_pass.setGeometry(70, 220, 200, 22)
        self.lbl_pass.setText("Contraseña")

        # QLineEdit: input_password
        self.input_password = QLineEdit(self)
        self.input_password.setObjectName("input_password")
        self.input_password.setGeometry(70, 245, 300, 40)
        self.input_password.setText("••••••••••••")
        self.input_password.setPlaceholderText("Contraseña")

        # QCheckBox: chk_remember
        self.chk_remember = QCheckBox(self)
        self.chk_remember.setObjectName("chk_remember")
        self.chk_remember.setGeometry(70, 298, 190, 26)
        self.chk_remember.setText("Mantener sesión activa")
        self.chk_remember.setChecked(True)

        # QPushButton: btn_ingresar
        self.btn_ingresar = QPushButton(self)
        self.btn_ingresar.setObjectName("btn_ingresar")
        self.btn_ingresar.setGeometry(70, 345, 300, 44)
        self.btn_ingresar.setText("Iniciar Sesión →")
        self.btn_ingresar.clicked.connect(lambda: self.navigate_requested.emit("DashboardWindow", "stacked"))

        # QPushButton: btn_soporte
        self.btn_soporte = QPushButton(self)
        self.btn_soporte.setObjectName("btn_soporte")
        self.btn_soporte.setGeometry(70, 400, 300, 34)
        self.btn_soporte.setText("Configurar Servidor")
        self.btn_soporte.clicked.connect(lambda: self.navigate_requested.emit("SettingsDialog", "modal"))


class DashboardWindow(QWidget):
    """Pantalla: Panel Principal — Monitor en Tiempo Real"""
    navigate_requested = Signal(str, str)  # (target_screen_name, mode)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("DashboardWindow")
        self.setWindowTitle("Panel Principal — Monitor en Tiempo Real")
        self.resize(820, 520)
        self._setup_ui()

    def _setup_ui(self):
        # QFrame: frame_sidebar
        self.frame_sidebar = QFrame(self)
        self.frame_sidebar.setObjectName("frame_sidebar")
        self.frame_sidebar.setGeometry(0, 0, 200, 520)

        # QLabel: lbl_dash_brand
        self.lbl_dash_brand = QLabel(self)
        self.lbl_dash_brand.setObjectName("lbl_dash_brand")
        self.lbl_dash_brand.setGeometry(20, 24, 160, 32)
        self.lbl_dash_brand.setText("NexusCloud")

        # QPushButton: btn_open_settings
        self.btn_open_settings = QPushButton(self)
        self.btn_open_settings.setObjectName("btn_open_settings")
        self.btn_open_settings.setGeometry(18, 80, 164, 38)
        self.btn_open_settings.setText("Ajustes Sistema")
        self.btn_open_settings.clicked.connect(lambda: self.navigate_requested.emit("SettingsDialog", "modal"))

        # QPushButton: btn_logout
        self.btn_logout = QPushButton(self)
        self.btn_logout.setObjectName("btn_logout")
        self.btn_logout.setGeometry(18, 455, 164, 38)
        self.btn_logout.setText("← Cerrar Sesión")
        self.btn_logout.clicked.connect(lambda: self.navigate_requested.emit("LoginWindow", "stacked"))

        # QLabel: lbl_welcome
        self.lbl_welcome = QLabel(self)
        self.lbl_welcome.setObjectName("lbl_welcome")
        self.lbl_welcome.setGeometry(225, 22, 360, 34)
        self.lbl_welcome.setText("Resumen de Infraestructura")

        # QFrame: card_cpu
        self.card_cpu = QFrame(self)
        self.card_cpu.setObjectName("card_cpu")
        self.card_cpu.setGeometry(225, 72, 275, 110)

        # QLabel: lbl_cpu_title
        self.lbl_cpu_title = QLabel(self)
        self.lbl_cpu_title.setObjectName("lbl_cpu_title")
        self.lbl_cpu_title.setGeometry(242, 85, 200, 24)
        self.lbl_cpu_title.setText("Carga de Clúster CPU")

        # QProgressBar: bar_cpu
        self.bar_cpu = QProgressBar(self)
        self.bar_cpu.setObjectName("bar_cpu")
        self.bar_cpu.setGeometry(242, 125, 240, 26)
        self.bar_cpu.setRange(0, 100)
        self.bar_cpu.setValue(68)

        # QFrame: card_mem
        self.card_mem = QFrame(self)
        self.card_mem.setObjectName("card_mem")
        self.card_mem.setGeometry(520, 72, 275, 110)

        # QLabel: lbl_mem_title
        self.lbl_mem_title = QLabel(self)
        self.lbl_mem_title.setObjectName("lbl_mem_title")
        self.lbl_mem_title.setGeometry(538, 85, 200, 24)
        self.lbl_mem_title.setText("Memoria Asignada (RAM)")

        # QProgressBar: bar_ram
        self.bar_ram = QProgressBar(self)
        self.bar_ram.setObjectName("bar_ram")
        self.bar_ram.setGeometry(538, 125, 240, 26)
        self.bar_ram.setRange(0, 100)
        self.bar_ram.setValue(84)

        # QTableWidget: tbl_nodes
        self.tbl_nodes = QTableWidget(self)
        self.tbl_nodes.setObjectName("tbl_nodes")
        self.tbl_nodes.setGeometry(225, 205, 570, 285)
        self.tbl_nodes.setColumnCount(4)
        self.tbl_nodes.setHorizontalHeaderLabels(["Nodo ID", "Región", "Latencia", "Estado"])
        self.tbl_nodes.setRowCount(3)


class SettingsDialog(QDialog):
    """Pantalla: Ajustes de Conexión (QDialog)"""
    navigate_requested = Signal(str, str)  # (target_screen_name, mode)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("SettingsDialog")
        self.setWindowTitle("Ajustes de Conexión (QDialog)")
        self.resize(420, 360)
        self._setup_ui()

    def _setup_ui(self):
        # QLabel: lbl_set_header
        self.lbl_set_header = QLabel(self)
        self.lbl_set_header.setObjectName("lbl_set_header")
        self.lbl_set_header.setGeometry(25, 20, 320, 30)
        self.lbl_set_header.setText("Parámetros del Servidor API")

        # QLineEdit: inp_endpoint
        self.inp_endpoint = QLineEdit(self)
        self.inp_endpoint.setObjectName("inp_endpoint")
        self.inp_endpoint.setGeometry(25, 70, 370, 38)
        self.inp_endpoint.setText("https://api.nexuscloud.io/v2")
        self.inp_endpoint.setPlaceholderText("URL Endpoint")

        # QComboBox: cmb_region
        self.cmb_region = QComboBox(self)
        self.cmb_region.setObjectName("cmb_region")
        self.cmb_region.setGeometry(25, 125, 370, 38)
        self.cmb_region.addItems(["US-East (Virginia)", "EU-Central (Frankfurt)", "SA-East (São Paulo)"])

        # QCheckBox: chk_tls
        self.chk_tls = QCheckBox(self)
        self.chk_tls.setObjectName("chk_tls")
        self.chk_tls.setGeometry(25, 180, 280, 28)
        self.chk_tls.setText("Forzar cifrado TLS 1.3 estricto")
        self.chk_tls.setChecked(True)

        # QPushButton: btn_guardar_ajustes
        self.btn_guardar_ajustes = QPushButton(self)
        self.btn_guardar_ajustes.setObjectName("btn_guardar_ajustes")
        self.btn_guardar_ajustes.setGeometry(215, 285, 180, 40)
        self.btn_guardar_ajustes.setText("Guardar y Volver")
        self.btn_guardar_ajustes.clicked.connect(lambda: self.navigate_requested.emit("DashboardWindow", "stacked"))

        # QPushButton: btn_cancelar
        self.btn_cancelar = QPushButton(self)
        self.btn_cancelar.setObjectName("btn_cancelar")
        self.btn_cancelar.setGeometry(25, 285, 170, 40)
        self.btn_cancelar.setText("Cancelar")
        self.btn_cancelar.clicked.connect(lambda: self.navigate_requested.emit("LoginWindow", "back"))


class QtFlowMainController(QMainWindow):
    """Controlador principal de navegación entre ventanas"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acceso al Sistema — PySide6")
        self.stack = QStackedWidget(self)
        self.setCentralWidget(self.stack)
        self.history = []

        # Instanciar pantallas
        self.screens = {}
        self.screens["LoginWindow"] = LoginWindow()
        self.screens["LoginWindow"].navigate_requested.connect(self.handle_navigation)
        self.stack.addWidget(self.screens["LoginWindow"])
        self.screens["DashboardWindow"] = DashboardWindow()
        self.screens["DashboardWindow"].navigate_requested.connect(self.handle_navigation)
        self.stack.addWidget(self.screens["DashboardWindow"])
        self.screens["SettingsDialog"] = SettingsDialog()
        self.screens["SettingsDialog"].navigate_requested.connect(self.handle_navigation)

        self.show_screen("LoginWindow")

    def show_screen(self, name: str):
        if name in self.screens:
            widget = self.screens[name]
            self.stack.setCurrentWidget(widget)
            self.resize(widget.width(), widget.height())
            self.setWindowTitle(widget.windowTitle())

    def handle_navigation(self, target_name: str, mode: str):
        if mode == "back" and self.history:
            prev_name = self.history.pop()
            self.show_screen(prev_name)
            return

        current = self.stack.currentWidget()
        if current:
            self.history.append(current.objectName())

        target = self.screens.get(target_name)
        if not target:
            return

        if mode == "modal" or isinstance(target, QDialog):
            target.exec()
        elif mode == "window":
            target.show()
        else:
            self.show_screen(target_name)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLESHEET)
    controller = QtFlowMainController()
    controller.show()
    sys.exit(app.exec())
