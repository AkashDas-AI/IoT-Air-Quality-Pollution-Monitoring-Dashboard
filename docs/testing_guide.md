# Testing Guide

## Overview

This document describes the testing strategy, testing workflow, validation procedures, and quality assurance practices used in the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The project includes a comprehensive automated test suite designed to verify the correctness, reliability, and stability of the core system components.

Testing ensures that critical modules such as AQI calculation, environmental simulation, data logging, cloud communication, report generation, and configuration management operate correctly under expected conditions.

---

# Testing Objectives

The testing framework was designed to achieve the following objectives:

* Verify functional correctness
* Detect regressions during development
* Validate system integration behavior
* Improve software reliability
* Simplify future maintenance
* Support safe feature expansion
* Encourage professional software engineering practices

---

# Test Architecture

The project follows a dedicated testing structure:

```text
tests/
│
├── __init__.py
├── test_aqi_calculator.py
├── test_cloud_client.py
├── test_config.py
├── test_logger.py
├── test_report_generator.py
└── test_simulator.py
```

Each test module validates a specific subsystem of the project.

---

# Test Coverage

## 1. AQI Calculation Engine

Test File:

```text
tests/test_aqi_calculator.py
```

Module Tested:

```text
simulation/core/aqi_calculator.py
```

Validates:

* AQI computation
* Pollution classification
* Threshold boundaries
* Alert generation
* AQI range lookup
* Summary generation

Example Scenarios:

* Good Air Quality
* Moderate Air Quality
* Poor Air Quality
* Hazardous Air Quality
* Alert threshold crossing

---

## 2. Environmental Simulation Engine

Test File:

```text
tests/test_simulator.py
```

Module Tested:

```text
simulation/core/simulator.py
```

Validates:

* Simulator initialization
* Temperature generation
* Humidity generation
* Gas concentration generation
* Pollution event simulation
* State management
* Simulator reset functionality

Example Scenarios:

* Normal environmental conditions
* Pollution spikes
* Hazardous pollution events
* Multiple reading generation

---

## 3. CSV Logging System

Test File:

```text
tests/test_logger.py
```

Module Tested:

```text
simulation/core/logger.py
```

Validates:

* CSV file creation
* Header generation
* Data persistence
* Dataset retrieval
* Latest record retrieval
* Record counting
* Dataset clearing

Example Scenarios:

* Single record insertion
* Multiple record insertion
* Empty dataset handling
* Metadata retrieval

---

## 4. ThingSpeak Cloud Client

Test File:

```text
tests/test_cloud_client.py
```

Module Tested:

```text
simulation/cloud/cloud_client.py
```

Validates:

* API configuration
* Payload generation
* Status encoding
* Alert encoding
* Upload handling
* Exception handling
* Connection testing

Example Scenarios:

* Successful upload
* Failed upload
* Missing API key
* Network failure simulation

---

## 5. Configuration System

Test File:

```text
tests/test_config.py
```

Modules Tested:

```text
simulation/config/constants.py
simulation/config/settings.py
```

Validates:

* Project constants
* AQI thresholds
* Environmental limits
* CSV schema
* ThingSpeak mappings
* File paths
* Runtime settings

Example Scenarios:

* Invalid thresholds
* Missing settings
* Incorrect configuration values

---

## 6. Report Generation Engine

Test File:

```text
tests/test_report_generator.py
```

Module Tested:

```text
simulation/reporting/report_generator.py
```

Validates:

* Dataset loading
* Statistics generation
* Pollution distribution analysis
* Environmental assessment
* TXT report generation
* PDF report generation

Example Scenarios:

* Report creation from datasets
* Empty dataset validation
* Output file generation

---

# Total Test Coverage

Current project coverage includes:

```text
Total Test Files : 6
Total Test Cases : 101
```

Covered Components:

```text
✓ AQI Engine
✓ Simulator
✓ Logger
✓ ThingSpeak Client
✓ Configuration System
✓ Report Generator
```

---

# Installing Test Dependencies

Install PyTest:

```bash
pip install pytest
```

Optional coverage reporting:

```bash
pip install pytest-cov
```

---

# Running Individual Tests

## AQI Calculator

```bash
pytest tests/test_aqi_calculator.py -v
```

---

## Simulator

```bash
pytest tests/test_simulator.py -v
```

---

## Logger

```bash
pytest tests/test_logger.py -v
```

---

## Cloud Client

```bash
pytest tests/test_cloud_client.py -v
```

---

## Configuration System

```bash
pytest tests/test_config.py -v
```

---

## Report Generator

```bash
pytest tests/test_report_generator.py -v
```

---

# Running Complete Test Suite

Run all tests:

```bash
pytest tests/ -v
```

or

```bash
python -m pytest tests/ -v
```

---

# Example Output

```text
==========================================
101 passed in 1.24s
==========================================
```

A successful execution indicates that all core project modules are functioning correctly.

---

# Running Tests with Coverage

Generate a coverage report:

```bash
python -m pytest tests/ --cov=simulation
```

Detailed coverage report:

```bash
python -m pytest tests/ --cov=simulation --cov-report=term-missing
```

Example:

```text
Name                                    Cover
---------------------------------------------
aqi_calculator.py                        100%
logger.py                                98%
cloud_client.py                          99%
simulator.py                             97%
report_generator.py                      98%
---------------------------------------------
TOTAL                                    98%
```

---

# Continuous Validation Workflow

Recommended workflow during development:

```text
Code Change
     ↓
Run Unit Tests
     ↓
Fix Issues
     ↓
Run Full Test Suite
     ↓
Verify ThingSpeak Integration
     ↓
Verify Dashboard Functionality
     ↓
Commit Changes
     ↓
Push to GitHub
```

---

# Expected Results

A successful project validation should confirm:

* AQI calculations are accurate
* Pollution classifications are correct
* Environmental simulation behaves realistically
* Data logging works correctly
* Cloud uploads function properly
* Reports are generated successfully
* Configuration values are valid
* No regressions have been introduced

---

# Troubleshooting

## Module Import Errors

Run tests from the project root directory:

```bash
python -m pytest tests/ -v
```

---

## Missing Dependencies

Install requirements:

```bash
pip install -r requirements.txt
```

---

## Failed Cloud Tests

Verify:

```text
.env
```

contains valid ThingSpeak credentials.

---

## Report Generation Failures

Verify:

```text
data/raw/air_quality_report.csv
```

exists and contains data.

---

# Conclusion

The testing framework provides automated validation for all major components of the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

By maintaining a dedicated test suite with over 100 automated test cases, the project follows industry-inspired software engineering practices and demonstrates a commitment to reliability, maintainability, and quality assurance.
