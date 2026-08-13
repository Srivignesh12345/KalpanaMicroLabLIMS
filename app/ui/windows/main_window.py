"""
Main Window for LIMS Core
Contains the primary application interface with sidebar navigation
"""
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from app.config.settings import settings
from app.core.logging_config import LoggerMixin
from app.ui.theme import Colors, theme


class SidebarButton(QPushButton):
    """Custom button for sidebar navigation"""
    
    def __init__(self, text: str, icon_color: str = Colors.PRIMARY, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.icon_color = icon_color
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {Colors.TEXT_PRIMARY};
                border: none;
                border-radius: 6px;
                padding: 12px 16px;
                text-align: left;
                font-size: 9pt;
            }}
            
            QPushButton:hover {{
                background-color: {Colors.SURFACE_VARIANT};
            }}
            
            QPushButton:checked {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_INVERTED};
                font-weight: 600;
            }}
        """)


class Sidebar(QFrame):
    """Sidebar navigation panel"""
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.buttons: list[SidebarButton] = []
        self.setup_ui()
    
    def setup_ui(self) -> None:
        """Setup sidebar UI"""
        self.setFixedWidth(240)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border-right: 1px solid {Colors.BORDER};
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # App title
        title_label = QLabel("KALPANA MICRO LAB")
        title_label.setStyleSheet(f"""
            QLabel {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_INVERTED};
                padding: 20px 16px;
                font-size: 12pt;
                font-weight: 700;
                border-bottom: 1px solid {Colors.BORDER};
            }}
        """)
        layout.addWidget(title_label)
        
        # Navigation buttons
        nav_items = [
            ("Dashboard", Colors.ICON_DASHBOARD),
            ("Patients", Colors.ICON_PATIENTS),
            ("Doctors", Colors.ICON_DOCTORS),
            ("Tests", Colors.ICON_ANALYTICS),
            ("Packages", Colors.ICON_ANALYTICS),
            ("Billing", Colors.ICON_BILLING),
            ("Sample Collection", Colors.ICON_SAMPLES),
            ("Laboratory", Colors.ICON_LABORATORY),
            ("Reports", Colors.ICON_REPORTS),
            ("Inventory", Colors.ICON_INVENTORY),
            ("Analytics", Colors.ICON_ANALYTICS),
            ("Settings", Colors.ICON_SETTINGS),
        ]
        
        nav_layout = QVBoxLayout()
        nav_layout.setContentsMargins(8, 16, 8, 16)
        nav_layout.setSpacing(4)
        
        for text, color in nav_items:
            button = SidebarButton(text, color)
            self.buttons.append(button)
            nav_layout.addWidget(button)
        
        nav_layout.addStretch()
        layout.addLayout(nav_layout)
        
        # Set first button as checked
        if self.buttons:
            self.buttons[0].setChecked(True)


class DashboardWidget(QWidget):
    """Dashboard placeholder widget"""
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self) -> None:
        """Setup dashboard UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        # Welcome section
        welcome_label = QLabel("Welcome to Kalpana Micro Lab LIMS")
        welcome_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18pt;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                padding-bottom: 8px;
            }}
        """)
        layout.addWidget(welcome_label)
        
        subtitle_label = QLabel("Laboratory Information Management System")
        subtitle_label.setStyleSheet(f"""
            QLabel {{
                font-size: 11pt;
                color: {Colors.TEXT_SECONDARY};
                padding-bottom: 24px;
            }}
        """)
        layout.addWidget(subtitle_label)
        
        # System status section
        status_frame = QFrame()
        status_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BACKGROUND};
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 24px;
            }}
        """)
        
        status_layout = QVBoxLayout(status_frame)
        status_layout.setSpacing(16)
        
        status_title = QLabel("System Status")
        status_title.setStyleSheet(f"""
            QLabel {{
                font-size: 12pt;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                padding-bottom: 8px;
            }}
        """)
        status_layout.addWidget(status_title)
        
        # Database status
        db_status = self._create_status_row("Database", "Connected", Colors.SUCCESS)
        status_layout.addWidget(db_status)
        
        # Application status
        app_status = self._create_status_row("Application", "Running", Colors.SUCCESS)
        status_layout.addWidget(app_status)
        
        # Version info
        version_status = self._create_status_row("Version", settings.app.version, Colors.TEXT_SECONDARY)
        status_layout.addWidget(version_status)
        
        layout.addWidget(status_frame)
        layout.addStretch()
    
    def _create_status_row(self, label: str, value: str, color: str) -> QWidget:
        """Create a status row widget"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        label_widget = QLabel(label)
        label_widget.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {Colors.TEXT_SECONDARY};
                font-weight: 500;
            }}
        """)
        layout.addWidget(label_widget)
        
        layout.addStretch()
        
        value_widget = QLabel(value)
        value_widget.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {color};
                font-weight: 600;
            }}
        """)
        layout.addWidget(value_widget)
        
        return widget


class MainWindow(QMainWindow, LoggerMixin):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.logger.info("Main window initialized")
    
    def setup_ui(self) -> None:
        """Setup main window UI"""
        self.setWindowTitle(f"{settings.app.name} - {settings.app.version}")
        self.setMinimumSize(settings.ui.window_min_width, settings.ui.window_min_height)
        self.resize(settings.ui.window_width, settings.ui.window_height)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)
        
        # Content area with stacked widget
        self.content_stack = QStackedWidget()
        main_layout.addWidget(self.content_stack)
        
        # Add dashboard as initial page
        dashboard = DashboardWidget()
        self.content_stack.addWidget(dashboard)
        
        # Connect sidebar buttons
        for i, button in enumerate(self.sidebar.buttons):
            button.clicked.connect(lambda checked, index=i: self._on_navigation_clicked(index))
    
    def _on_navigation_clicked(self, index: int) -> None:
        """Handle navigation button clicks"""
        # Update button states
        for i, button in enumerate(self.sidebar.buttons):
            button.setChecked(i == index)
        
        # For now, all buttons show the dashboard
        # In future milestones, this will switch between different modules
        self.logger.info("Navigation clicked", index=index)
