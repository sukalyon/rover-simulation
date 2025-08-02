# AI-Driven Rover Simulation

Real-time mapping and tracking simulation of an autonomous rover on Mars-like terrain.

## Overview

This project simulates the movement, environmental sensing, and route planning of a virtual rover on an unknown surface (e.g., Mars). The simulation provides a comprehensive visualization of complex robotic navigation and autonomous system principles in a virtual environment.

## Features (MVP)

- 3D Terrain Visualization using SRTM/DEM data
- Basic Route Planning between start and target points
- Static Rover Positioning and Manual Path Following
- PyQt6-based GUI with Open3D Integration

## Prerequisites

- Python 3.12 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ai-rover-simulation.git
cd ai-rover-simulation
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
AI-Driven-Rover-Simulation/
├── src/
│   ├── main.py           # Main application and PyQt6 window
│   ├── gui.py            # Interface elements and layout
│   ├── map_renderer.py   # Open3D 3D visualization
│   ├── data_loader.py    # SRTM/DEM data loading and preprocessing
│   ├── path_planner.py   # A*/Dijkstra route finding
│   ├── rover.py          # Rover state and movement logic
│   └── sensor_simulator.py# Sensor simulation
├── data/                 # SRTM/DEM data files
├── screenshots/          # Application screenshots
├── requirements.txt      # Project dependencies
└── README.md            # This file
```

## Usage

To run the simulation:

```bash
python src/main.py
```

## Development

- Code formatting is done using `black`
- Tests are written using `pytest`
- Follow PEP 8 style guidelines

## License

[MIT License](LICENSE)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request 