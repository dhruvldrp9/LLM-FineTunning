from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="llm-fine-tuning",
    version="0.1.0",
    author="LLM Fine Tuning Project",
    author_email="your.email@example.com",
    description="A comprehensive project for fine-tuning Large Language Models",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/llm-fine-tuning",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.3.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.3.0",
            "pre-commit>=3.0.0",
        ],
        "gpu": [
            "torch>=2.0.0+cu118",
            "torchvision>=0.15.0+cu118",
            "torchaudio>=2.0.0+cu118",
        ],
    },
    entry_points={
        "console_scripts": [
            "llm-train=src.training.cli:main",
            "llm-evaluate=src.evaluation.cli:main",
            "llm-extract-pdf=src.data.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="llm, fine-tuning, transformers, machine-learning, nlp",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/llm-fine-tuning/issues",
        "Source": "https://github.com/yourusername/llm-fine-tuning",
        "Documentation": "https://github.com/yourusername/llm-fine-tuning#readme",
    },
)

