import cv2
import numpy as np

def generate_synthetic_image(width=640, height=480):
    """
    Generates a synthetic image with various colors and shapes for testing.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Fill with a subtle gradient background
    for y in range(height):
        img[y, :, 0] = int(255 * (y / height) * 0.5)  # Blue channel gradient
    for x in range(width):
        img[:, x, 1] = int(255 * (x / width) * 0.5)   # Green channel gradient

    # Draw a bright red rectangle
    cv2.rectangle(img, (50, 50), (200, 150), (0, 0, 255), -1)

    # Draw a vivid blue circle
    cv2.circle(img, (300, 200), 70, (255, 0, 0), -1)

    # Draw a thick green line
    cv2.line(img, (400, 100), (550, 300), (0, 255, 0), 5)

    # Add some white text
    text = "Hello Region Blender!"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1
    font_thickness = 2
    text_size = cv2.getTextSize(text, font, font_scale, font_thickness)[0]
    text_x = (width - text_size[0]) // 2
    text_y = height - 50
    cv2.putText(img, text, (text_x, text_y), font, font_scale, (255, 255, 255), font_thickness, cv2.LINE_AA)

    return img

def main():
    image_width = 640
    image_height = 480
    output_filename = "region_blended_output.png"
    blur_kernel_size = 25 # Median blur kernel size, must be an odd integer

    if blur_kernel_size % 2 == 0:
        print(f"Warning: Median blur kernel size ({blur_kernel_size}) must be odd. Adjusting to {blur_kernel_size + 1}.")
        blur_kernel_size += 1

    print("Generating synthetic image...")
    original_image = generate_synthetic_image(image_width, image_height)

    # --- Define the Region of Interest (ROI) programmatically ---
    # Due to the headless environment constraint, interactive click-and-drag
    # is not possible. The ROI is defined here with fixed coordinates.
    # You can modify these (x1, y1) and (x2, y2) values to change the blur region.
    # (x1, y1) is the top-left corner, (x2, y2) is the bottom-right corner.
    x1, y1 = 150, 100
    x2, y2 = 450, 350

    # Ensure ROI coordinates are within image bounds
    x1 = max(0, x1)
    y1 = max(0, y1)
    x2 = min(image_width, x2)
    y2 = min(image_height, y2)

    if x2 <= x1 or y2 <= y1:
        print("Error: Invalid ROI coordinates. Region is empty or inverted. No blur applied.")
        cv2.imwrite(output_filename, original_image)
        print(f"Original image saved to {output_filename}")
        return

    print(f"Defined ROI: Top-left ({x1},{y1}), Bottom-right ({x2},{y2})")

    # Create a copy of the original image to place the blurred ROI into
    output_image = original_image.copy()

    # Extract the ROI from the image
    roi = original_image[y1:y2, x1:x2]

    if roi.size == 0:
        print("Warning: Extracted ROI is empty. No blur applied.")
        cv2.imwrite(output_filename, original_image)
        print(f"Original image saved to {output_filename}")
        return

    print(f"Applying median blur with kernel size {blur_kernel_size} to the ROI...")
    # Apply median blur to the extracted ROI
    blurred_roi = cv2.medianBlur(roi, blur_kernel_size)

    # Place the blurred ROI back into the output image
    output_image[y1:y2, x1:x2] = blurred_roi

    print(f"Saving result to {output_filename}...")
    # Save the resulting image to a file
    cv2.imwrite(output_filename, output_image)
    print(f"Script finished successfully. Output saved to {output_filename}")

if __name__ == "__main__":
    main()