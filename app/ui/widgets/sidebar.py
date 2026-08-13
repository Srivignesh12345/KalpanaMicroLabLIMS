"""
Sidebar Navigation Widget for LIMS Core
Provides navigation menu for the application
"""
from typing import Callable

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.core.logging_config import LoggerMixin
from app.ui.theme import Colors, theme


class Sidebar(LoggerMixin, QFrame):
    """Sidebar navigation widget"""
    
    # Signal emitted when navigation item is clicked
    navigation_requested = Signal(str)
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._setup_ui()
        self._setup_navigation_items()
    
    def _setup_ui(self) -> None:
        """Setup the sidebar UI"""
        self.setFixedWidth(250)
        self.setFrameShape(QFrame.StyledPanel)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {theme.colors.SURFACE};
                border-right: 1px solid {theme.colors.BORDER};
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # App logo/title
        self._setup_header(layout)
        
        # Navigation list
        self._setup_navigation(layout)
        
        # User info section (bottom)
        self._setup_user_section(layout)
    
    def _setup_header(self, layout: QVBoxLayout) -> None:
        """Setup the sidebar header with app name"""
        header = QWidget()
        header.setStyleSheet(f"""
            QWidget {{
                background-color: {theme.colors.PRIMARY};
                padding: 20px;
            }}
        """)
        
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 20, 20, 20)
        
        app_name = QLabel("KALPANA MICRO LAB")
        app_name.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_INVERTED};
                font-size: 14pt;
                font-weight: bold;
                background-color: transparent;
            }}
        """)
        app_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        app_version = QLabel("LIMS Core")
        app_version.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_INVERTED};
                font-size: 9pt;
                background-color: transparent;
                opacity: 0.9;
            }}
        """)
        app_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        header_layout.addWidget(app_name)
        header_layout.addWidget(app_version)
        
        layout.addWidget(header)
    
    def _setup_navigation(self, layout: QVBoxLayout) -> None:
        """Setup the navigation list"""
        self.nav_list = QListWidget()
        self.nav_list.setStyleSheet(f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                padding: 12px 20px;
                border-bottom: 1px solid {theme.colors.BORDER_LIGHT};
                color: {theme.colors.TEXT_PRIMARY};
                font-size: 9pt;
            }}
            QListWidget::item:hover {{
                background-color: {theme.colors.SURFACE_VARIANT};
            }}
            QListWidget::item:selected {{
                background-color: {theme.colors.PRIMARY};
                color: {theme.colors.TEXT_INVERTED};
                border-left: 4px solid {theme.colors.PRIMARY_DARK};
            }}
        """)
        
        layout.addWidget(self.nav_list)
        layout.addStretch()
    
    def _setup_user_section(self, layout: QVBoxLayout) -> None:
        """Setup the user section at the bottom"""
        user_section = QWidget()
        user_section.setStyleSheet(f"""
            QWidget {{
                background-color: {theme.colors.SURFACE_VARIANT};
                border-top: 1px solid {theme.colors.BORDER};
                padding: 15px;
            }}
        """)
        
        user_layout = QVBoxLayout(user_section)
        user_layout.setContentsMargins(15, 15, 15, 15)
        
        user_label = QLabel("User: Reception")
        user_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_PRIMARY};
                font-size: 9pt;
                font-weight: 600;
                background-color: transparent;
            }}
        """)
        
        logout_btn = QPushButton("Logout")
        logout_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {theme.colors.TEXT_SECONDARY};
                border: 1px solid {theme.colors.BORDER};
                border-radius: 4px;
                padding: 6px;
                font-size: 8pt;
            }}
            QPushButton:hover {{
                background-color: {theme.colors.BORDER};
                color: {theme.colors.TEXT_PRIMARY};
            }}
        """)
        
        user_layout.addWidget(user_label)
        user_layout.addWidget(logout_btn)
        
        layout.addWidget(user_section)
    
    def _setup_navigation_items(self) -> None:
        """Setup navigation menu items"""
        navigation_items = [
            ("Dashboard", "dashboard", theme.colors.ICON_DASHBOARD),
            ("Patients", "patients", theme.colors.ICON_PATIENTS),
            ("Doctors", "doctors", theme.colors.ICON_DOCTORS),
            ("Test Catalogue", "tests", theme.colors.ICON_LABORATORY),
            ("Packages", "packages", theme.colors.ICON_INVENTORY),
            ("Billing", "billing", theme.colors.ICON_BILLING),
            ("Sample Collection", "samples", theme.colors.ICON_SAMPLES),
            ("Laboratory", "laboratory", theme.colors.ICON_LABORATORY),
            ("Reports", "reports", theme.colors.ICON_REPORTS),
            ("Inventory", "inventory", theme.colors.ICON_INVENTORY),
            ("Analytics", "analytics", theme.colors.ICON_ANALYTICS),
            ("Notifications", "notifications", theme.colors.ICON_NOTIFICATIONS),
            ("Settings", "settings", theme.colors.ICON_SETTINGS),
        ]
        
        for display_name, item_id, color in navigation_items:
            item = QListWidgetItem(display_name)
            item.setData(Qt.ItemDataRole.UserRole, item_id)
            self.nav_list.addItem(item)
        
        # Connect item clicked signal
        self.nav_list.itemClicked.connect(self._on_item_clicked)
        
        # Select first item by default
        if self.nav_list.count() > 0:
            self.nav_list.setCurrentRow(0)
    
    def _on_item_clicked(self, item: QListWidgetItem) -> None:
        """Handle navigation item click"""
        item_id = item.data(Qt.ItemDataRole.UserRole)
        self.logger.info("Navigation requested", item=item_id)
        self.navigation_requested.emit(item_id)
    
    def set_current_item(self, item_id: str) -> None:
        """Set the current navigation item by ID"""
        for i in range(self.nav_list.count()):
            item = self.nav_list.item(i)
            if item.data(Qt.ItemDataRole.UserRole) == item_id:
                self.nav_list.setCurrentItem(item)
                break
