"""WCAG contrast ratio between two hex colours.

Usage: python contrast_check.py "#0f6cbd" "#ffffff"
"""
import sys


def luminance(hex_colour):
    hex_colour = hex_colour.lstrip("#")
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    r, g, b = linear
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


if __name__ == "__main__":
    fg, bg = sys.argv[1], sys.argv[2]
    ratio = contrast(fg, bg)
    verdict = "text OK" if ratio >= 4.5 else ("marks only" if ratio >= 3 else "fails")
    print(f"{fg} on {bg}: {ratio:.2f}:1 ({verdict})")
