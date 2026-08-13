from pathlib import Path

from setuptools import find_packages, setup

ROOT = Path(__file__).parent
readme = (ROOT / "README.md").read_text(encoding="utf-8")

setup(
    name="fluxwire",
    version="1.0.0",
    author="utahisnotastate",
    description="A reactive dataflow hardware abstraction layer for microcontrollers.",
    long_description=readme,
    long_description_content_type="text/markdown",
    url="https://github.com/utahisnotastate/FluxWire",
    project_urls={
        "Documentation": "https://github.com/utahisnotastate/FluxWire/tree/main/docs",
        "Source": "https://github.com/utahisnotastate/FluxWire",
        "Issues": "https://github.com/utahisnotastate/FluxWire/issues",
    },
    packages=find_packages(exclude=["examples", "docs", "tests"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Topic :: Education",
        "Topic :: Software Development :: Embedded Systems",
    ],
    python_requires=">=3.8",
    install_requires=[
        "mpremote>=0.4.0",
        "esptool>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "flux-deploy=fluxwire.deploy:main",
        ],
    },
)
