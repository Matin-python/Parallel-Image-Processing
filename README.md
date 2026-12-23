# Parallel Image Processing System

A Python project that explores the performance of sequential processing, multithreading, and multiprocessing in image processing using OpenCV.

## Overview

This project demonstrates how a large image can be divided into smaller sections and processed using different execution approaches.

The main objective is to compare the performance of:

- Sequential processing
- Multithreading
- Multiprocessing

The project uses OpenCV to perform several image-processing operations and Python's `concurrent.futures` module to implement parallel execution.

The same image-processing function is used for all three tiled approaches to ensure a consistent performance comparison.


## Features

- Load and process large images using OpenCV.
- Convert images to grayscale.
- Apply bilateral, median, and Gaussian filtering.
- Detect edges using the Canny algorithm.
- Apply morphological closing.
- Divide images into four overlapping sections.
- Reconstruct the processed sections into a complete image.
- Implement sequential, multithreaded, and multiprocessing approaches.
- Measure and compare execution times.
- Verify the correctness of parallel processing results.


## Technologies

- **Python:** Main programming language.
- **OpenCV:** Image processing and computer vision operations.
- **NumPy:** Image array manipulation and output verification.
- **Matplotlib:** Image visualization and performance comparison.
- **Concurrent Futures:** Implementation of multithreading and multiprocessing.


## How It Works

### 1. Image Loading

The project loads an image using OpenCV and examines its dimensions, shape, and data type.

### 2. Image Processing

The main image-processing pipeline consists of six operations:

1. **Grayscale Conversion:** Converts the original BGR image into a single-channel grayscale image.
2. **Bilateral Filtering:** Reduces noise while preserving important edges.
3. **Median Filtering:** Removes additional noise using a median filter.
4. **Gaussian Blurring:** Smooths the image before edge detection.
5. **Canny Edge Detection:** Detects edges in the image.
6. **Morphological Closing:** Connects nearby edge regions and helps close small gaps.

### 3. Image Partitioning

The image is divided into four sections:

- Top-left
- Top-right
- Bottom-left
- Bottom-right

An overlapping border, also known as a *halo*, is added around internal section boundaries to reduce processing artifacts.

After processing, the overlapping areas are removed, and the four sections are combined to reconstruct the final image.

### 4. Processing Approaches

**Sequential Processing**

Each image section is processed one after another. This implementation serves as the baseline for the main performance comparison.

**Multithreading**

`ThreadPoolExecutor` is used to process image sections concurrently using multiple threads.

**Multiprocessing**

`ProcessPoolExecutor` is used to process image sections using separate Python processes.

The project also includes a separate full-image sequential baseline using grayscale conversion, Gaussian blurring, and Canny edge detection. This is a basic demonstration and is not included in the main benchmark because it uses a different processing pipeline.

### 5. Performance Comparison

The three tiled implementations are evaluated using the same input image and processing function.

The benchmark uses:

- Four workers for parallel execution.
- One warm-up run.
- Seven measurement runs.
- Median execution time for comparison.

The measured execution time includes task creation, processing, result collection, and image reconstruction. Executor creation is excluded from the timed calls.

**Benchmark Results**

The following results were obtained using a 4000 × 6000 pixel image:

| Method | Median Execution Time | Speedup |
|---|:---:|:---:|
| Sequential | 1.4184 s | 1.00× |
| Multithreading | 0.5072 s | 2.80× |
| Multiprocessing | 1.2021 s | 1.18× |

Multithreading achieved the best performance in this experiment, reducing execution time by approximately 64.2% compared with sequential tiled processing.

Multiprocessing also improved performance, but its additional overhead made it less effective for this particular workload.

### 6. Output Verification

To verify the correctness of the implementations, NumPy's `array_equal()` function is used to compare their output images.

The results were:

```text
Sequential vs Threading: True
Sequential vs Multiprocessing: True
Different pixels: 0
```

Both parallel implementations


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Matin-python/Parallel-Image-Processing.git
cd Parallel-Image-Processing
```

### 2. Install the required libraries

```bash
pip install -r requirements.txt
```

### 3. Prepare the input image

Place your input image inside the `images` directory.

Update the image path in the notebook if necessary:

```python
image_path = "images/sample.jpg"
```


## How to Run

Open `Parallel-Image-Processing.ipynb` using Jupyter Notebook or VS Code.

Run the notebook cells in order to:

1. Load and visualize the input image.
2. Define the image-processing and partitioning functions.
3. Execute sequential tiled processing.
4. Execute multithreaded processing.
5. Execute multiprocessing.
6. Compare execution times.
7. Verify the output images.

**Note:** The `image_worker.py` file must remain in the project directory because it contains the processing function used by the notebook, including multiprocessing.


## Project Structure

```text
Parallel-Image-Processing/
│
├── images
|   └──sample.jpg
|
├── Parallel-Image-Processing.ipynb
├── image_worker.py
├── LICENSE
├── README.md
└── requirements.txt
```


## Requirements

The project uses the following Python libraries:

```text
numpy
opencv-python
matplotlib
```


## Limitations

- Performance results depend on hardware specifications, image dimensions, and processing operations.
- Multiprocessing introduces additional overhead when transferring image data between processes.
- The current implementation divides the image into four sections and uses four workers.
- The halo reduces boundary artifacts, but tiled processing may not always produce exactly the same result as processing the entire image in one operation.
- Benchmark results may vary depending on system load and other running applications.


## Future Improvements

Possible extensions to this project include:

- Supporting different numbers of image sections and workers.
- Testing the system with images of different sizes.
- Adding more image-processing algorithms.
- Comparing performance on different hardware configurations.
- Exploring other parallel processing techniques.


## Contributing

Contributions, suggestions, and improvements are welcome.

If you find an issue or have an idea for improving the project, feel free to open an issue or submit a pull request.


## License

This project is licensed under the **MIT License**.

See the `LICENSE` file for more information.


## Author

**Mohammad Reza Bakhshandeh**

Electrical Engineering (Electronics) Graduate

Interested in Python Development, Machine Learning, Computer Vision, Artificial Intelligence, and Data Science.
