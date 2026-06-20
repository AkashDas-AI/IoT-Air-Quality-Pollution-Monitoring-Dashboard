"""
Configuration Package Initialization.

This package centralizes all configuration-related resources used throughout
the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The configuration layer is responsible for providing a single source of truth
for system-wide constants, environment variables, file paths, AQI thresholds,
simulation parameters, cloud dashboard credentials, and operational settings.

Modules:

* constants.py
    Stores static mathematical constants, AQI breakpoints, pollution
    classifications, sensor calibration values, and threshold definitions.

* settings.py
    Loads environment variables from .env files and exposes application
    configuration values such as API keys, channel identifiers, file paths,
    logging parameters, and simulation timing intervals.

Benefits:

* Eliminates hard-coded values throughout the codebase
* Simplifies maintenance and future configuration changes
* Improves portability between development and deployment environments
* Supports both simulation and hardware implementations
* Provides a clean separation between business logic and configuration logic

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"