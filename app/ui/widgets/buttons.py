"""
Custom Button Widgets for LIMS Core
Reusable button components with consistent styling
"""
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton, QWidget

from app.ui.theme import Colors


class PrimaryButton(QPushButton):
    """Primary action button with green theme"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_INVERTED};
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 9pt;
            }}
            
            QPushButton:hover {{
                background-color: {Colors.PRIMARY_DARK};
            }}
            
            QPushButton:pressed {{
                background-color: {Colors.PRIMARY_DARK};
            }}
            
            QPushButton:disabled {{
                background-color: {Colors.TEXT_DISABLED};
                color: {Colors.TEXT_INVERTED};
            }}
        """)


class SecondaryButton(QPushButton):
    """Secondary action button with border"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BACKGROUND};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 9pt;
            }}
            
            QPushButton:hover {{
                background-color: {Colors.SURFACE_VARIANT};
                border-color: {Colors.BORDER_DARK};
            }}
            
            QPushButton:pressed {{
                background-color: {Colors.SURFACE_VARIANT};
            }}
            
            QPushButton:disabled {{
                color: {Colors.TEXT_DISABLED};
                border-color: {Colors.BORDER_LIGHT};
            }}
        """)


class DangerButton(QPushButton):
    """Danger/destructive action button with red theme"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.DANGER};
                color: {Colors.TEXT_INVERTED};
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 9pt;
            }}
            
            QPushButton:hover {{
                background-color: #B91C1C;
            }}
            
            QPushButton:pressed {{
                background-color: #B91C1C;
            }}
            
            QPushButton:disabled {{
                background-color: {Colors.TEXT_DISABLED};
                color: {Colors.TEXT_INVERTED};
            }}
        """)


class SuccessButton(QPushButton):
    """Success action button with green theme"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.SUCCESS};
                color: {Colors.TEXT_INVERTED};
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 9pt;
            }}
            
            QPushButton:hover {{
                background-color: {Colors.PRIMARY_DARK};
            }}
            
            QPushButton:pressed {{
                background-color: {Colors.PRIMARY_DARK};
            }}
            
            QPushButton:disabled {{
                background-color: {Colors.TEXT_DISABLED};
                color: {Colors.TEXT_INVERTED};
            }}
        """)


class IconButton(QPushButton):
    """Icon-only button for toolbar actions"""
    
    def __init__(self, icon_text: str, tooltip: str = "", parent: Optional[QWidget] = None):
        super().__init__(icon_text, parent)
        self.setToolTip(tooltip)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(32, 32)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 4px;
                font-size: 14pt;
                font-weight: 600;
            }}
            
            QPushButton:hover {{
                background-color: {Colors.SURFACE_VARIANT};
                border-color: {Colors.PRIMARY};
                color: {Colors.PRIMARY};
            }}
            
            QPushButton:pressed {{
                background-color: {Colors.SURFACE_VARIANT};
            }}
            
            QPushButton:disabled {{
                color: {Colors.TEXT_DISABLED};
                border-color: {Colors.BORDER_LIGHT};
            }}
        """)
