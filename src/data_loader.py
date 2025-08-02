"""
Data loader module for AI-Driven Rover Simulation.
This module handles loading and preprocessing of SRTM/DEM data.
"""

import numpy as np
import rasterio
from rasterio.errors import RasterioIOError


class DataLoader:
    """Handles loading and preprocessing of terrain data."""
    
    def __init__(self):
        self.dataset = None
        self.elevation_data = None
        self.transform = None
    
    def load_srtm_tiff(self, filepath: str) -> tuple[bool, str]:
        """
        Load SRTM/DEM data from a TIFF file.
        
        Args:
            filepath: Path to the TIFF file.
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Open the raster file
            self.dataset = rasterio.open(filepath)
            
            # Read the data into a numpy array
            self.elevation_data = self.dataset.read(1).astype(np.float32)
            
            # Store the transform for coordinate conversion
            self.transform = self.dataset.transform
            
            return True, "Data loaded successfully"
            
        except RasterioIOError as e:
            return False, f"Error loading file: {str(e)}"
        except Exception as e:
            return False, f"Unexpected error: {str(e)}"
    
    def pixel_to_coords(self, row: int, col: int) -> tuple[float, float]:
        """
        Convert pixel coordinates to real-world coordinates.
        
        Args:
            row: Pixel row number
            col: Pixel column number
            
        Returns:
            tuple: (x, y) coordinates in the real-world space
        """
        if self.transform is None:
            raise ValueError("No data loaded. Call load_srtm_tiff first.")
        
        # Use rasterio's transform to convert pixel coordinates to real-world coordinates
        x, y = self.transform * (col, row)
        return x, y
    
    def coords_to_pixel(self, x: float, y: float) -> tuple[int, int]:
        """
        Convert real-world coordinates to pixel coordinates.
        
        Args:
            x: X coordinate in real-world space
            y: Y coordinate in real-world space
            
        Returns:
            tuple: (row, col) pixel coordinates
        """
        if self.transform is None:
            raise ValueError("No data loaded. Call load_srtm_tiff first.")
        
        # Use rasterio's transform to convert real-world coordinates to pixel coordinates
        row, col = ~self.transform * (x, y)
        return int(row), int(col)
    
    def get_elevation_data(self) -> np.ndarray:
        """
        Get the loaded elevation data.
        
        Returns:
            np.ndarray: The elevation data as a 2D numpy array
        """
        if self.elevation_data is None:
            raise ValueError("No data loaded. Call load_srtm_tiff first.")
        return self.elevation_data
    
    def get_bounds(self) -> tuple[float, float, float, float]:
        """
        Get the geographical bounds of the loaded data.
        
        Returns:
            tuple: (left, bottom, right, top) bounds in real-world coordinates
        """
        if self.dataset is None:
            raise ValueError("No data loaded. Call load_srtm_tiff first.")
        return self.dataset.bounds 