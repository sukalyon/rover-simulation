#!/usr/bin/env python3
"""
Main application module for AI-Driven Rover Simulation.
This module initializes the PyQt6 application and the main window.
"""

import sys
from PyQt6.QtWidgets import QApplication
from gui import MainWindow


def main():
    """Initialize and run the application."""
    app = QApplication(sys.argv)
    
    # Create and show the main window
    window = MainWindow()
    window.show()
    
    # Start the event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main() 