"""
Dashboard Widget for LIMS Core
Main dashboard with system status and overview
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from app.core.logging_config import LoggerMixin
from app.ui.theme import Colors, theme


class Dashboard(LoggerMixin, QWidget):
    """Dashboard widget showing system overview"""
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self) -> None:
        """Setup the dashboard UI"""
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {theme.colors.BACKGROUND};
            }}
        """)
        
        # Create scroll area for content
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: {theme.colors.BACKGROUND};
            }}
        """)
        
        # Content widget
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Welcome message
        self._setup_welcome_section(layout)
        
        # System status cards
        self._setup_status_cards(layout)
        
        # Quick actions
        self._setup_quick_actions(layout)
        
        layout.addStretch()
        
        scroll_area.setWidget(content)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll_area)
    
    def _setup_welcome_section(self, layout: QVBoxLayout) -> None:
        """Setup welcome message section"""
        welcome_frame = QFrame()
        welcome_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {theme.colors.PRIMARY};
                border-radius: 12px;
                padding: 30px;
            }}
        """)
        
        welcome_layout = QVBoxLayout(welcome_frame)
        welcome_layout.setContentsMargins(30, 30, 30, 30)
        
        welcome_label = QLabel("Welcome to Kalpana Micro Lab LIMS")
        welcome_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_INVERTED};
                font-size: 18pt;
                font-weight: bold;
                background-color: transparent;
            }}
        """)
        
        subtitle_label = QLabel("Laboratory Information Management System")
        subtitle_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_INVERTED};
                font-size: 11pt;
                background-color: transparent;
                opacity: 0.9;
            }}
        """)
        
        welcome_layout.addWidget(welcome_label)
        welcome_layout.addWidget(subtitle_label)
        
        layout.addWidget(welcome_frame)
    
    def _setup_status_cards(self, layout: QVBoxLayout) -> None:
        """Setup system status cards"""
        cards_frame = QFrame()
        cards_layout = QGridLayout(cards_frame)
        cards_layout.setSpacing(15)
        
        # Create status cards
        cards = [
            ("Database", "Connected", theme.colors.SUCCESS),
            ("Application", "Running", theme.colors.SUCCESS),
            ("Version", "1.0.0", theme.colors.INFO),
            ("Environment", "Development", theme.colors.WARNING),
        ]
        
        for i, (title, status, color) in enumerate(cards):
            card = self._create_status_card(title, status, color)
            cards_layout.addWidget(card, 0, i)
        
        layout.addWidget(cards_frame)
    
    def _create_status_card(self, title: str, status: str, color: str) -> QFrame:
        """Create a status card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {theme.colors.SURFACE};
                border: 1px solid {theme.colors.BORDER};
                border-radius: 8px;
                padding: 20px;
            }}
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_SECONDARY};
                font-size: 9pt;
                font-weight: 600;
                background-color: transparent;
            }}
        """)
        
        status_label = QLabel(status)
        status_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 14pt;
                font-weight: bold;
                background-color: transparent;
            }}
        """)
        
        card_layout.addWidget(title_label)
        card_layout.addWidget(status_label)
        
        return card
    
    def _setup_quick_actions(self, layout: QVBoxLayout) -> None:
        """Setup quick actions section"""
        actions_frame = QFrame()
        actions_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {theme.colors.SURFACE};
                border: 1px solid {theme.colors.BORDER};
                border-radius: 8px;
                padding: 20px;
            }}
        """)
        
        actions_layout = QVBoxLayout(actions_frame)
        actions_layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel("Quick Actions")
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_PRIMARY};
                font-size: 12pt;
                font-weight: bold;
                background-color: transparent;
            }}
        """)
        
        actions_layout.addWidget(title_label)
        
        # Add placeholder for quick actions
        placeholder = QLabel("Quick actions will be available in future milestones")
        placeholder.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_SECONDARY};
                font-size: 9pt;
                background-color: transparent;
                padding: 10px 0;
            }}
        """)
        
        actions_layout.addWidget(placeholder)
        
        layout.addWidget(actions_frame)
