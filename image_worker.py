import cv2

cv2.setNumThreads(1)


def process_section(task):

    section, crop_y1, crop_y2, crop_x1, crop_x2 = task

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(section, cv2.COLOR_BGR2GRAY)

    # Step 2: Bilateral filtering
    bilateral = cv2.bilateralFilter(gray, d=9, sigmaColor=75, sigmaSpace=75)

    # Step 3: Median filtering
    median = cv2.medianBlur(bilateral, 7)

    # Step 4: Gaussian blur
    blurred = cv2.GaussianBlur(median, (5, 5), 0)

    # Step 5: Canny edge detection
    edges = cv2.Canny(blurred, 100, 200)

    # Step 6: Morphological closing
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))

    processed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=1)

    # Remove the overlapping border
    result = processed[crop_y1:crop_y2,
                       crop_x1:crop_x2
                      ]

    return result
