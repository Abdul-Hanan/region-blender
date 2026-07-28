# region-blender

Applies a median blur filter within a specified rectangular image region.

This project demonstrates how to define a region of interest (ROI) within an image and apply a median blur filter exclusively to that region, saving the modified image to a file.

## Features

-   Generates a synthetic image for standalone testing.
-   Programmatically defines a rectangular ROI.
-   Applies `cv2.medianBlur` to the specified ROI.
-   Saves the resulting image to `region_blended_output.png`.

## Headless Environment Note

The original idea included interactive click-and-drag for ROI selection. However, this implementation is designed for headless server environments (without a GUI). Therefore:

-   No graphical windows or user interaction are used (`cv2.imshow`, `cv2.waitKey` etc., are explicitly avoided).
-   The region of interest is defined programmatically within `main.py` using fixed coordinates. You can modify the `x1, y1, x2, y2` variables in the `main` function to experiment with different blur regions.
-   All visual output is saved to an image file.

## Requirements

You will need Python 3 and the following packages:
-   `opencv-python`
-   `numpy`

These are listed in `requirements.txt`.

## How to Run

1.  **Clone the repository (or save the files):**
    If you have the files, place `main.py` and `requirements.txt` in the same directory.

2.  **Install dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Run the script:**
    ```bash
    python main.py
    ```

4.  **View the output:**
    A file named `region_blended_output.png` will be created in the same directory, showing the original image with the defined region blurred.