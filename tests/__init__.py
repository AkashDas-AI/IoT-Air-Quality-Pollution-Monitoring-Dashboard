"""
Test Suite Package Initialization.

This package contains the complete testing framework for the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The testing layer is responsible for validating the correctness,
reliability, stability, and consistency of the application's
core functionality before deployment.

The tests ensure that critical modules such as AQI computation,
environmental simulation, data logging, cloud communication,
report generation, and configuration management behave as
expected under both normal and edge-case scenarios.

Modules:

* test_aqi_calculator.py
    Verifies AQI calculations, pollution category classification,
    threshold boundaries, and alert generation logic.

* test_simulator.py
    Validates environmental telemetry generation including
    temperature, humidity, gas concentration, and pollution
    event simulation behavior.

* test_logger.py
    Tests CSV dataset creation, record insertion, dataset loading,
    historical retrieval, and logging consistency.

* test_cloud_client.py
    Verifies ThingSpeak payload generation, configuration
    validation, upload request structure, and cloud
    communication behavior.

* test_report_generator.py
    Validates TXT report generation, PDF report generation,
    dataset summarization, and report file creation.

* test_config.py
    Tests environment variable loading, configuration values,
    file paths, simulation settings, and system constants.

Testing Objectives:

* Verify functional correctness
* Detect regressions during development
* Validate module integration behavior
* Improve software reliability
* Simplify future maintenance
* Support safe feature expansion
* Encourage industry-standard development practices

Benefits:

* Early bug detection
* Improved code quality
* Increased confidence during refactoring
* Easier debugging and troubleshooting
* Better long-term maintainability
* Professional software engineering workflow

The testing architecture is intentionally separated from the
application source code to maintain modularity and allow
independent validation of system components.

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"