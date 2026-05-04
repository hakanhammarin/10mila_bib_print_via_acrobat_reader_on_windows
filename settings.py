#!/usr/bin/env python3
"""
Central configuration file for 10mila bib generation and printing scripts.
All configurable variables are defined here for easy maintenance.
"""

from pathlib import Path
from reportlab.lib.units import mm

# ==================== General Paths ====================
BASE_DIR = Path(__file__).parent
BIB_RANGES_CSV = BASE_DIR / "bib_ranges.csv"
RELAY_TEMPLATES_CSV = BASE_DIR / "relay_templates.csv"

# ==================== PDF Generation Settings ====================
# Input/Output directories for bib generation
BIB_INPUT_CSV = BASE_DIR / "input_bib.csv"
BIB_OUTPUT_DIR = BASE_DIR / "out_bibs_20260407"
BIB_TEMPLATES_DIR = BASE_DIR / "bibs"

# PDF version preservation
PRESERVE_PDF_VERSION = True  # Preserve PDF version from source PDFs (e.g., PDF 1.7)

# Page dimensions (A5 Landscape: 210 x 148 mm)
PAGE_WIDTH_MM = 225
PAGE_HEIGHT_MM = 160
PAGE_WIDTH = PAGE_WIDTH_MM * mm
PAGE_HEIGHT = PAGE_HEIGHT_MM * mm

# Page margins (in mm)
MARGIN_RIGHT_MM = 0
MARGIN_LEFT_MM = 0
MARGIN_TOP_MM = 0
MARGIN_BOTTOM_MM = 0
MARGIN_RIGHT = MARGIN_RIGHT_MM * mm
MARGIN_LEFT = MARGIN_LEFT_MM * mm
MARGIN_TOP = MARGIN_TOP_MM * mm
MARGIN_BOTTOM = MARGIN_BOTTOM_MM * mm

# Reserved background regions (ratios of page height)
UPPER_RESERVED_RATIO = 1.0 / 3.0  # upper 1/3
LOWER_RESERVED_RATIO = 1.0 / 5.0  # lower 1/5

# ==================== Font Settings ====================
# Font directory and file paths
FONTS_DIR = BASE_DIR / "fonts"
FONT_SFNS_ROUNDED = FONTS_DIR / "SFNSRounded.ttf"
FONT_ROBOTO_MEDIUM = FONTS_DIR / "Inter_24pt-SemiBold.ttf"
FONT_ROBOTO_REGULAR = FONTS_DIR / "Roboto-Regular.ttf"

# Font names (after registration)
FONT_BIG = "Roboto-Medium"
FONT_SMALL = "Roboto-Medium"
FONT_BARCODE_SMALL = "Roboto-Regular"

# ==================== Bib Number Display Settings ====================
# Bib number sizing (in points)
BIB_FONT_SIZE_PT = 220  # font size in points
BIB_FONT_SIZE_MM = BIB_FONT_SIZE_PT / 2.834645669  # equivalent in mm (~28mm)
BIB_FONT_SIZE_MIN_PT = 10  # minimum font size in points

# Bib number positioning (relative to page dimensions)
BIB_VERTICAL_CENTER_OFFSET = 0.45  # baseline compensation factor
BIB_HORIZONTAL_CENTER = 0.5  # center position (0.5 = middle)
BIB_CHAR_SPACING = 1  # extra spacing between characters in points (optical kerning)

# ==================== Leg Number Display Settings ====================
# Leg number sizing (in points)
LEG_FONT_SIZE_PT = 140  # font size in points
LEG_FONT_SIZE_MM = LEG_FONT_SIZE_PT / 2.834645669  # equivalent in mm (~14mm)
LEG_FONT_SIZE_MIN_PT = 6  # minimum font size in points

# Leg number positioning (in mm from edges)
LEG_X_FROM_RIGHT_MM = 16
LEG_Y_FROM_TOP_MM = 47
LEG_X_FROM_RIGHT = LEG_X_FROM_RIGHT_MM * mm
LEG_Y_FROM_TOP = LEG_Y_FROM_TOP_MM * mm

# ==================== Barcode Settings ====================
# Barcode dimensions
BARCODE_WIDTH_MM = 0.6  # mm per narrow bar
BARCODE_HEIGHT_MM = 9.0  # height when horizontal (before rotation)
BARCODE_WIDTH = BARCODE_WIDTH_MM * mm
BARCODE_HEIGHT = BARCODE_HEIGHT_MM * mm
BARCODE_WIDTH_MULTIPLIER = 0.3  # additional width scaling
BARCODE_CHECKSUM = False

# Barcode positioning (absolute from edges in mm)
BARCODE_X_FROM_RIGHT_MM = 10    # barcode center distance from right edge
BARCODE_Y_FROM_BOTTOM_MM = 70   # barcode center distance from bottom edge (centered vertically)

# Barcode internal positioning offsets (in points for fine-tuning)
BARCODE_DRAW_X_OFFSET_PT = 50   # horizontal fine-tune offset for barcode drawing
BARCODE_TEXT_X_OFFSET_PT = 100  # horizontal fine-tune offset for barcode text
BARCODE_TEXT_Y_OFFSET_PT = 5    # vertical fine-tune offset for barcode text

# Barcode text settings
BARCODE_TEXT_SIZE_BASE = 20
BARCODE_TEXT_SIZE_MIN = 2
BARCODE_TEXT_SIZE_MULTIPLIER = 0.7
BARCODE_TEXT_GAP_MM = 1
BARCODE_TEXT_GAP = BARCODE_TEXT_GAP_MM * mm

# Line spacing
LINE_GAP_RATIO = 0.08  # gap between lines as ratio of page height

# ==================== PDF Flattening Settings ====================
# Directories for PDF flattening
FLATTEN_INPUT_DIR = BASE_DIR / "bibs"
FLATTEN_OUTPUT_DIR = BASE_DIR / "bibs_flattened"

# Ghostscript settings
GS_DEVICE = "pdfwrite"
GS_PDF_SETTINGS = "/prepress"

# ==================== CUPS Printing Settings (macOS/Linux) ====================
# CUPS printer configuration
CUPS_PRINTER_NAME = "_192_168_1_100"
CUPS_SOURCE_DIR = BASE_DIR / "out_bibs"
CUPS_TARGET_DIR = CUPS_SOURCE_DIR / "printed"

# CUPS print options
CUPS_MEDIA = "Custom.160x225mm"
CUPS_INPUT_SLOT = "Upper"
CUPS_FIT_TO_PAGE = "true"
CUPS_SCALING = "100"
CUPS_SIDES = "one-sided"
CUPS_ORIENTATION = "4"  # 3=Portrait, 4=Landscape (90°), 5=Reverse Portrait, 6=Reverse Landscape (270°)
CUPS_PRINT_SCALING = "none"  # none=no scaling/margin adjustment, fit=fit to page, fill=fill page

# ==================== Windows Printing Settings ====================
# Windows printer configuration
WIN_PRINTER_NAME = "OKIC542PS"
WIN_SOURCE_DIR = r"C:\bibs\out_bibs"
WIN_CUSTOM_PAPER_NAME = "BIB_160x225"
WIN_INPUT_SLOT = "Tray 5"

# Windows paper dimensions (in tenths of mm)
WIN_PAPER_LENGTH = 2250  # 225 mm × 10
WIN_PAPER_WIDTH = 1600   # 160 mm × 10

# Windows tray selection
WIN_TRAY_NUMBER = 9  # Tray 5 mapping for Xerox 6510

# Windows DEVMODE flags
WIN_PAPER_SIZE_CUSTOM = 0  # DMPAPER_USER for custom size

# ==================== Helper Functions ====================
def get_cups_print_options():
    """Returns CUPS print options as a dictionary."""
    return {
        "media": CUPS_MEDIA,
        "InputSlot": CUPS_INPUT_SLOT,
        "fit-to-page": CUPS_FIT_TO_PAGE,
        "scaling": CUPS_SCALING,
        "sides": CUPS_SIDES,
        "orientation-requested": CUPS_ORIENTATION,
        "print-scaling": CUPS_PRINT_SCALING,
    }

def mm_to_pt(mm_value):
    """Convert millimeters to points."""
    return mm_value * mm

def calculate_bib_position(width, height, font_size):
    """Calculate the x, y position for centered bib number."""
    x = width * BIB_HORIZONTAL_CENTER
    y = (height * BIB_HORIZONTAL_CENTER) - (font_size * BIB_VERTICAL_CENTER_OFFSET)
    return x, y

def calculate_leg_position(width, height):
    """Calculate the x, y position for leg number."""
    x = width - LEG_X_FROM_RIGHT
    y = height - LEG_Y_FROM_TOP
    return x, y

def calculate_barcode_position(width, height):
    """Calculate the x, y position for barcode center (absolute from edges)."""
    x = width - (BARCODE_X_FROM_RIGHT_MM * mm)
    y = BARCODE_Y_FROM_BOTTOM_MM * mm
    return x, y
