from setuptools import setup, find_packages

setup(
    name="iot-air-quality-dashboard",
    version="1.0.0",
    description="IoT-Based Air Quality & Pollution Monitoring Dashboard",
    author="Akash Das",
    license="MIT",

    packages=find_packages(),

    include_package_data=True,

    install_requires=[
        "pandas>=2.2.0",
        "numpy>=2.0.0",
        "plotly>=6.0.0",
        "streamlit>=1.45.0",
        "requests>=2.32.0",
        "python-dotenv>=1.1.0",
        "matplotlib>=3.10.0",
        "python-dateutil>=2.9.0",
        "tqdm>=4.67.0"
    ],

    python_requires=">=3.11",

    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering",
        "Topic :: Software Development"
    ]
)