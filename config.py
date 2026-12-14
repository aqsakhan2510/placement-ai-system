"""Central configuration and path constants for the Placement AI System."""
import os

PROJECT_ROOT = "/content/drive/MyDrive/placement_ai_system"

DATA_DIR = os.path.join(PROJECT_ROOT, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
SAMPLE_DATA_DIR = os.path.join(DATA_DIR, "sample")

MODELS_DIR = os.path.join(PROJECT_ROOT, "models")
SRC_DIR = os.path.join(PROJECT_ROOT, "src")
APP_DIR = os.path.join(PROJECT_ROOT, "app")
NOTEBOOKS_DIR = os.path.join(PROJECT_ROOT, "notebooks")
REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")
