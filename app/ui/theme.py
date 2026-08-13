"""
Design System for LIMS Core
White + Green Medical Theme
"""
from dataclasses import dataclass
from typing import Final

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication


@dataclass(frozen=True)
class Colors:
    """Color palette for LIMS Core medical theme"""
    
    # Primary Colors
    PRIMARY: Final = "#16A34A"  # Medical Green
    PRIMARY_DARK: Final = "#15803D"
    PRIMARY_LIGHT: Final = "#22C55E"
    
    # Background Colors
    BACKGROUND: Final = "#FFFFFF"  # Pure White
    SURFACE: Final = "#F8FAFC"  # Light Gray Surface
    SURFACE_VARIANT: Final = "#F1F5F9"
    
    # Border Colors
    BORDER: Final = "#E5E7EB"
    BORDER_LIGHT: Final = "#F3F4F6"
    BORDER_DARK: Final = "#D1D5DB"
    
    # Text Colors
    TEXT_PRIMARY: Final = "#1F2937"
    TEXT_SECONDARY: Final = "#64748B"
    TEXT_DISABLED: Final = "#9CA3AF"
    TEXT_INVERTED: Final = "#FFFFFF"
    
    # Status Colors
    SUCCESS: Final = "#16A34A"
    WARNING: Final = "#F59E0B"
    DANGER: Final = "#DC2626"
    INFO: Final = "#2563EB"
    
    # Functional Icon Colors (contextual)
    ICON_DASHBOARD: Final = "#16A34A"  # Green
    ICON_PATIENTS: Final = "#2563EB"  # Blue
    ICON_DOCTORS: Final = "#0891B2"  # Cyan
    ICON_BILLING: Final = "#F59E0B"  # Orange
    ICON_PAYMENTS: Final = "#16A34A"  # Green
    ICON_SAMPLES: Final = "#DC2626"  # Red
    ICON_LABORATORY: Final = "#9333EA"  # Purple
    ICON_REPORTS: Final = "#059669"  # Emerald
    ICON_INVENTORY: Final = "#D97706"  # Amber
    ICON_ANALYTICS: Final = "#4F46E5"  # Indigo
    ICON_NOTIFICATIONS: Final = "#F59E0B"  # Amber
    ICON_ALERTS: Final = "#DC2626"  # Red
    ICON_SETTINGS: Final = "#6B7280"  # Gray
    ICON_WHATSAPP: Final = "#25D366"  # WhatsApp Green
    ICON_EMAIL: Final = "#2563EB"  # Blue
    ICON_QR: Final = "#1F2937"  # Dark/Black
    
    # Additional UI Colors
    SHADOW: Final = "rgba(0, 0, 0, 0.1)"
    OVERLAY: Final = "rgba(0, 0, 0, 0.5)"
    
    @classmethod
    def get_color(cls, color_name: str) -> QColor:
        """Get QColor from color name"""
        color_value = getattr(cls, color_name.upper(), cls.PRIMARY)
        return QColor(color_value)


class Theme:
    """Theme manager for LIMS Core application"""
    
    def __init__(self):
        self.colors = Colors()
    
    def apply_theme(self, app: QApplication) -> None:
        """Apply the white/green medical theme to the application"""
        palette = QPalette()
        
        # Set color roles
        palette.setColor(QPalette.Window, QColor(self.colors.SURFACE))
        palette.setColor(QPalette.WindowText, QColor(self.colors.TEXT_PRIMARY))
        palette.setColor(QPalette.Base, QColor(self.colors.BACKGROUND))
        palette.setColor(QPalette.AlternateBase, QColor(self.colors.SURFACE_VARIANT))
        palette.setColor(QPalette.ToolTipBase, QColor(self.colors.TEXT_PRIMARY))
        palette.setColor(QPalette.ToolTipText, QColor(self.colors.TEXT_INVERTED))
        palette.setColor(QPalette.Text, QColor(self.colors.TEXT_PRIMARY))
        palette.setColor(QPalette.Button, QColor(self.colors.BACKGROUND))
        palette.setColor(QPalette.ButtonText, QColor(self.colors.TEXT_PRIMARY))
        palette.setColor(QPalette.BrightText, QColor(self.colors.DANGER))
        palette.setColor(QPalette.Link, QColor(self.colors.PRIMARY))
        palette.setColor(QPalette.Highlight, QColor(self.colors.PRIMARY))
        palette.setColor(QPalette.HighlightedText, QColor(self.colors.TEXT_INVERTED))
        
        app.setPalette(palette)
        app.setStyle("Fusion")
    
    def get_stylesheet(self) -> str:
        """Generate Qt stylesheet for the theme"""
        return f"""
        /* LIMS Core Medical Theme */
        
        QMainWindow {{
            background-color: {self.colors.SURFACE};
        }}
        
        QWidget {{
            background-color: {self.colors.BACKGROUND};
            color: {self.colors.TEXT_PRIMARY};
            font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            font-size: 9pt;
        }}
        
        QPushButton {{
            background-color: {self.colors.PRIMARY};
            color: {self.colors.TEXT_INVERTED};
            border: none;
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: 600;
        }}
        
        QPushButton:hover {{
            background-color: {self.colors.PRIMARY_DARK};
        }}
        
        QPushButton:pressed {{
            background-color: {self.colors.PRIMARY_DARK};
        }}
        
        QPushButton:disabled {{
            background-color: {self.colors.TEXT_DISABLED};
            color: {self.colors.TEXT_INVERTED};
        }}
        
        QLineEdit, QTextEdit, QPlainTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
            border: 1px solid {self.colors.BORDER};
            border-radius: 4px;
            padding: 6px;
            background-color: {self.colors.BACKGROUND};
        }}
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus {{
            border: 2px solid {self.colors.PRIMARY};
        }}
        
        QTableWidget {{
            border: 1px solid {self.colors.BORDER};
            background-color: {self.colors.BACKGROUND};
            gridline-color: {self.colors.BORDER_LIGHT};
        }}
        
        QTableWidget::item {{
            padding: 6px;
        }}
        
        QTableWidget::item:selected {{
            background-color: {self.colors.PRIMARY};
            color: {self.colors.TEXT_INVERTED};
        }}
        
        QHeaderView::section {{
            background-color: {self.colors.SURFACE_VARIANT};
            color: {self.colors.TEXT_PRIMARY};
            padding: 8px;
            border: none;
            border-bottom: 2px solid {self.colors.BORDER};
            font-weight: 600;
        }}
        
        QScrollBar:vertical {{
            background-color: {self.colors.SURFACE_VARIANT};
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {self.colors.BORDER};
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {self.colors.BORDER_DARK};
        }}
        
        QTabWidget::pane {{
            border: 1px solid {self.colors.BORDER};
            background-color: {self.colors.BACKGROUND};
        }}
        
        QTabBar::tab {{
            background-color: {self.colors.SURFACE_VARIANT};
            color: {self.colors.TEXT_SECONDARY};
            padding: 10px 20px;
            border: 1px solid {self.colors.BORDER};
            border-bottom: none;
        }}
        
        QTabBar::tab:selected {{
            background-color: {self.colors.BACKGROUND};
            color: {self.colors.PRIMARY};
            border-bottom: 2px solid {self.colors.BACKGROUND};
        }}
        
        QGroupBox {{
            border: 1px solid {self.colors.BORDER};
            border-radius: 6px;
            margin-top: 12px;
            padding-top: 12px;
            font-weight: 600;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 12px;
            padding: 0 6px;
        }}
        
        QLabel {{
            color: {self.colors.TEXT_PRIMARY};
        }}
        
        QStatusBar {{
            background-color: {self.colors.SURFACE_VARIANT};
            color: {self.colors.TEXT_SECONDARY};
        }}
        
        QMenuBar {{
            background-color: {self.colors.SURFACE};
            border-bottom: 1px solid {self.colors.BORDER};
        }}
        
        QMenuBar::item {{
            padding: 8px 12px;
            background-color: transparent;
        }}
        
        QMenuBar::item:selected {{
            background-color: {self.colors.PRIMARY};
            color: {self.colors.TEXT_INVERTED};
        }}
        
        QMenu {{
            background-color: {self.colors.BACKGROUND};
            border: 1px solid {self.colors.BORDER};
        }}
        
        QMenu::item {{
            padding: 8px 24px;
        }}
        
        QMenu::item:selected {{
            background-color: {self.colors.PRIMARY};
            color: {self.colors.TEXT_INVERTED};
        }}
        """


# Global theme instance
theme = Theme()
