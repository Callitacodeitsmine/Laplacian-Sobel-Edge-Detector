# Laplacian & Sobel Edge Detector

A Python script using **OpenCV**, **NumPy**, and **Matplotlib** that loads an image in grayscale and computes edge maps using **Laplacian**, horizontal/vertical **Sobel** derivatives (`sobelX`, `sobelY`), and a combined Sobel edge mask.

## Features
- **Multiple Edge Representations:** Computes `Laplacian`, `sobelX`, `sobelY`, and `sobelCombined` (`cv2.bitwise_or`).
- **Configurable Input & Colormap:** Set `IMAGE_PATH` for your target image and choose a valid Matplotlib colormap (such as `"gray"`).
- **Input Validation:** Verifies that the image exists and loads properly before running edge filters.

## Prerequisites
- **Python 3.8+**
- **Required Packages:**
  ```bash
  pip install opencv-python numpy matplotlib
