# Image Batch Converter

A CLI tool to batch-convert images to a specific format and resolution.

## Features
- Convert images to **PNG, JPEG, BMP, or GIF**.
- Resize images to a specified **width and height**.
- Supports **single files or entire directories**.
- Preserves the original filename (only changes the extension).

## Requirements
- Python 3.6+
- Pillow (`pip install pillow`)

## Installation
```bash
# Clone the repository
git clone https://github.com/Femirins/image-batch-converter.git
cd image-batch-converter

# Create a virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install pillow
```

## Usage
```bash
# Convert a single image
python3 image_converter.py --input input.jpg --output ./converted --format png --width 800 --height 600

# Convert all images in a directory
python3 image_converter.py --input ./images --output ./converted --format jpeg --width 1024 --height 768
```

## Example
```bash
# Convert all images in `test_images/` to 200x200 PNGs and save to `converted_images/`
python3 image_converter.py --input test_images --output converted_images --format png --width 200 --height 200
```

## License
This project is licensed under the **MIT License**.