from setuptools import setup, find_packages
from pathlib import Path
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="shapez",
    version="0.2.1",
    packages=find_packages(),
    install_requires=[],
    author="Wesley",
    description="Draw shapes and towers using turtle graphics.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    python_requires=">=3.8",
)