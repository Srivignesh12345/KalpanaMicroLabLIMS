"""
Theme Tests for LIMS Core
Tests UI theme and color system
"""
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QApplication
import sys

from app.ui.theme import Colors, Theme


def test_colors_exist():
    """Test that all color constants are defined"""
    assert hasattr(Colors, 'PRIMARY')
    assert hasattr(Colors, 'BACKGROUND')
    assert hasattr(Colors, 'TEXT_PRIMARY')
    assert hasattr(Colors, 'SUCCESS')
    assert hasattr(Colors, 'WARNING')
    assert hasattr(Colors, 'DANGER')


def test_colors_values():
    """Test that color values are valid hex codes"""
    assert Colors.PRIMARY == "#16A34A"
    assert Colors.BACKGROUND == "#FFFFFF"
    assert Colors.TEXT_PRIMARY == "#1F2937"


def test_get_color():
    """Test that get_color returns QColor"""
    color = Colors.get_color('PRIMARY')
    assert isinstance(color, QColor)
    assert color.name() == Colors.PRIMARY.lower()


def test_get_color_invalid():
    """Test that get_color handles invalid color names"""
    color = Colors.get_color('INVALID_COLOR')
    # Should return primary color as default
    assert isinstance(color, QColor)
    assert color.name() == Colors.PRIMARY.lower()


def test_theme_initialization():
    """Test that theme can be initialized"""
    theme = Theme()
    assert theme is not None
    assert theme.colors is not None


def test_theme_get_stylesheet():
    """Test that theme can generate stylesheet"""
    theme = Theme()
    stylesheet = theme.get_stylesheet()
    assert isinstance(stylesheet, str)
    assert len(stylesheet) > 0
    assert "LIMS Core Medical Theme" in stylesheet


def test_theme_apply():
    """Test that theme can be applied to QApplication"""
    if not QApplication.instance():
        app = QApplication(sys.argv)
    else:
        app = QApplication.instance()
    
    theme = Theme()
    theme.apply_theme(app)
    
    # Should not raise any exceptions
    assert app.palette() is not None
