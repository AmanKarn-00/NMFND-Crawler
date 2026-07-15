"""
NMFND Dataset Builder
Project Structure Generator

Author: Sandesh Kunwar
"""

from pathlib import Path

# ============================
# Project Name
# ============================

PROJECT = "NMFND"

# ============================
# Folders
# ============================

folders = [

    # Root
    PROJECT,

    # Dataset
    f"{PROJECT}/data",
    f"{PROJECT}/data/images",
    f"{PROJECT}/data/images/real",
    f"{PROJECT}/data/images/fake",

    # Database
    f"{PROJECT}/database",

    # Logs
    f"{PROJECT}/logs",

    # Config
    f"{PROJECT}/config",

    # Crawlers
    f"{PROJECT}/crawler",

    # Site Parsers
    f"{PROJECT}/crawler/parsers",

    # Utilities
    f"{PROJECT}/utils",

    # Training
    f"{PROJECT}/training",

    # Models
    f"{PROJECT}/models",

    # Experiments
    f"{PROJECT}/experiments",

    # Notebooks
    f"{PROJECT}/notebooks",

    # Documentation
    f"{PROJECT}/docs",

]

# ============================
# Create folders
# ============================

for folder in folders:

    Path(folder).mkdir(parents=True, exist_ok=True)

print("Folders created successfully!")

# ============================
# Create empty files
# ============================

files = [

    f"{PROJECT}/README.md",

    f"{PROJECT}/requirements.txt",

    f"{PROJECT}/main.py",

    f"{PROJECT}/config/settings.py",

    f"{PROJECT}/database/database.py",

    f"{PROJECT}/crawler/rss.py",

    f"{PROJECT}/crawler/downloader.py",

    f"{PROJECT}/crawler/exporter.py",

    f"{PROJECT}/crawler/parser_factory.py",

    f"{PROJECT}/crawler/parsers/base.py",

    f"{PROJECT}/crawler/parsers/bbc.py",

    f"{PROJECT}/crawler/parsers/onlinekhabar.py",

    f"{PROJECT}/crawler/parsers/setopati.py",

    f"{PROJECT}/crawler/parsers/factcheck.py",

    f"{PROJECT}/utils/logger.py",

    f"{PROJECT}/utils/helpers.py",

]

for file in files:

    Path(file).touch(exist_ok=True)

print("Files created successfully!")