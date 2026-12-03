from pathlib import Path
import cv2
from matplotlib import pyplot as plt
import numpy as np


def detect_edges(
    image_path: str,
    laplacian_ksize: int = 3,
    colormap: str = "gray",
    show_plot: bool = True,
) -> dict[str, np.ndarray]:
    """Load an image in grayscale and compute Laplacian and Sobel gradient outputs."""
    source_file = Path(image_path)
    if not source_file.exists():
        raise FileNotFoundError(
            f"Input image '{source_file}' was not found. "
            "Update 'IMAGE_PATH' with the name or path of your image file (e.g., 'your_image.jpg')."
        )

    img = cv2.imread(str(source_file), cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(
            f"Could not read image '{source_file}'. "
            "Provide a valid image file such as .jpg, .jpeg, or .png."
        )

    lap = cv2.Laplacian(img, cv2.CV_64F, ksize=laplacian_ksize)
    lap_abs = np.uint8(np.absolute(lap))

    sobel_x = cv2.Sobel(img, cv2.CV_64F, 1, 0)
    sobel_y = cv2.Sobel(img, cv2.CV_64F, 0, 1)

    sobel_x_abs = np.uint8(np.absolute(sobel_x))
    sobel_y_abs = np.uint8(np.absolute(sobel_y))
    sobel_combined = cv2.bitwise_or(sobel_x_abs, sobel_y_abs)

    results = {
        "image": img,
        "Laplacian": lap_abs,
        "sobelX": sobel_x_abs,
        "sobelY": sobel_y_abs,
        "sobelCombined": sobel_combined,
    }

    if show_plot:
        titles = list(results.keys())
        images = list(results.values())

        for idx in range(len(images)):
            plt.subplot(2, 3, idx + 1)
            plt.imshow(images[idx], cmap=colormap)
            plt.title(titles[idx])
            plt.xticks([])
            plt.yticks([])

        plt.tight_layout()
        plt.show()

    return results


if __name__ == "__main__":
    # Replace "your_image.jpg" with the actual file name or path of your target image.
    IMAGE_PATH = "your_image.jpg"
    detect_edges(image_path=IMAGE_PATH, laplacian_ksize=3, colormap="gray", show_plot=True)
