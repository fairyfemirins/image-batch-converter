#!/usr/bin/env python3
"""
Image Batch Converter - A CLI tool to batch-convert images to a specific format and resolution.

Usage:
  python3 image_converter.py --input <input_path> --output <output_dir> --format <format> --width <width> --height <height>

Example:
  python3 image_converter.py --input ./images --output ./converted --format png --width 800 --height 600
"""

import argparse
import os
from PIL import Image


def convert_image(input_path: str, output_path: str, img_format: str, width: int, height: int) -> None:
    """Convert a single image to the specified format and resolution."""
    try:
        with Image.open(input_path) as img:
            # Resize the image
            resized_img = img.resize((width, height))
            
            # Save the image in the specified format
            output_file = os.path.join(output_path, f"{os.path.splitext(os.path.basename(input_path))[0]}.{img_format}")
            resized_img.save(output_file, format=img_format.upper())
            print(f"Converted: {input_path} -> {output_file}")
    except Exception as e:
        print(f"Error converting {input_path}: {e}")


def batch_convert(input_path: str, output_dir: str, img_format: str, width: int, height: int) -> None:
    """Batch convert images in a directory."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if os.path.isfile(input_path):
        convert_image(input_path, output_dir, img_format, width, height)
    elif os.path.isdir(input_path):
        for filename in os.listdir(input_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                input_file = os.path.join(input_path, filename)
                convert_image(input_file, output_dir, img_format, width, height)
    else:
        print(f"Error: {input_path} is not a valid file or directory.")


def main():
    parser = argparse.ArgumentParser(description="Batch convert images to a specific format and resolution.")
    parser.add_argument("--input", required=True, help="Input file or directory containing images.")
    parser.add_argument("--output", required=True, help="Output directory for converted images.")
    parser.add_argument("--format", required=True, choices=['png', 'jpeg', 'bmp', 'gif'], help="Output image format.")
    parser.add_argument("--width", type=int, required=True, help="Output image width.")
    parser.add_argument("--height", type=int, required=True, help="Output image height.")
    
    args = parser.parse_args()
    batch_convert(args.input, args.output, args.format, args.width, args.height)


if __name__ == "__main__":
    main()