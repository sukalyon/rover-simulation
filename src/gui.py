"""
GUI module for AI-Driven Rover Simulation.
This module contains the main window and all GUI elements.
"""

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QFileDialog,
)
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    """Main window of the application."""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface."""
        # Set window properties
        self.setWindowTitle("AI-Driven Rover Simulation")
        self.setMinimumSize(800, 600)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Create left panel for controls
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # Add controls to left panel
        load_map_btn = QPushButton("Load Map")
        load_map_btn.clicked.connect(self.load_map)
        left_layout.addWidget(load_map_btn)
        
        select_points_btn = QPushButton("Select Points")
        select_points_btn.clicked.connect(self.select_points)
        left_layout.addWidget(select_points_btn)
        
        plan_path_btn = QPushButton("Plan Path")
        plan_path_btn.clicked.connect(self.plan_path)
        left_layout.addWidget(plan_path_btn)
        
        step_simulation_btn = QPushButton("Step Forward")
        step_simulation_btn.clicked.connect(self.step_simulation)
        left_layout.addWidget(step_simulation_btn)
        
        # Add stretch to push buttons to the top
        left_layout.addStretch()
        
        # Create right panel for 3D visualization
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        visualization_placeholder = QLabel("3D Visualization Area")
        visualization_placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(visualization_placeholder)
        
        # Add panels to main layout
        main_layout.addWidget(left_panel, stretch=1)
        main_layout.addWidget(right_panel, stretch=4)
    
    def load_map(self):
        """Open file dialog to load SRTM/DEM file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open SRTM/DEM File",
            "",
            "TIFF Files (*.tif *.tiff);;All Files (*)"
        )
        if file_path:
            # TODO: Implement map loading functionality
            print(f"Selected file: {file_path}")
    
    def select_points(self):
        """Enable point selection mode."""
        # TODO: Implement point selection functionality
        print("Point selection mode enabled")
    
    def plan_path(self):
        """Calculate path between selected points."""
        # TODO: Implement path planning functionality
        print("Planning path...")
    
    def step_simulation(self):
        """Move rover one step forward along the planned path."""
        # TODO: Implement simulation step functionality
        print("Stepping simulation forward...") 