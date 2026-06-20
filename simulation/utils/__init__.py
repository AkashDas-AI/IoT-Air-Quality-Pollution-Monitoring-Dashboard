"""
Utility Package Initialization.

This package contains reusable helper functions and utility components used
throughout the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The utilities layer provides common functionality that does not belong to a
specific business logic module but is required by multiple parts of the system.

Typical responsibilities include:

* Mathematical helper functions
* Random walk generation
* Environmental noise modeling
* Timestamp formatting
* Data validation
* File system helpers
* Unit conversions
* General-purpose reusable functions

The primary goal of this package is to improve code maintainability by
eliminating duplicate logic across simulation, analytics, logging,
visualization, and cloud communication modules.

Modules:

* helpers.py
    Collection of reusable utility functions supporting simulation and
    data processing workflows.

Benefits:

* Cleaner code organization
* Improved modularity
* Easier testing and debugging
* Reduced code duplication
* Better scalability for future project expansion

Project Workflow:

Simulation Engine
        │
        ▼
Utility Functions
        │
        ▼
Data Processing
        │
        ▼
Logging / Visualization / Cloud Upload

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

__version__ = "1.0.0"
__author__ = "Akash Das"