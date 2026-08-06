# Image Annotation Tool

## Project Overview

The Retail Image Annotation Tool is a Computer Vision application developed using Python and OpenCV. It provides a menu-driven interface to perform various image processing operations on retail images, including drawing shapes, image preprocessing, edge detection, contour detection, and image annotation.

The application allows users to process retail images and save the output images for further analysis.

---

# Features

- Drawing Shapes
  - Rectangle
  - Circle
  - Line
  - Text

- Image Preprocessing
  - Average Blur
  - Gaussian Blur
  - Median Blur
  - Binary Threshold
  - Adaptive Threshold
  - Otsu Threshold

- Edge Detection
  - Canny
  - Sobel
  - Laplacian
  - Apply All

- Contour Detection
  - Detect Contours
  - Draw Contours

- Image Annotation
  - Draw Bounding Boxes
  - Add Product Labels
  - Save Annotated Images
  - Save Annotation Coordinates

---

# Technologies Used

- Python
- OpenCV
- NumPy

---

# Project Structure

```
Retail_Image_Annotation_Tool/
│
├── images/
│
├── output/
│
├── annotations/
│
├── main.py
├── drawing_tool.py
├── blurring.py
├── threshold.py
├── edge_detection.py
├── contour.py
├── annotation_tool.py
│
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project folder

```bash
cd Retail_Image_Annotation_Tool
```

Install the required packages

```bash
python -m pip install -r requirements.txt
```

---

# How to Run

Run the application

```bash
python main.py
```

---

# Application Workflow

1. Start the application.
2. Select an operation from the main menu.
3. Enter the image path.
4. Choose the required image processing operation.
5. View the processed image.
6. The processed image is automatically saved in the **output** folder.
7. Annotated images and annotation files are saved in the appropriate folders.

---

# Output

Processed images are saved in

```
output/
```

Annotation files are saved in

```
annotations/
```

---

# Requirements

- Python 3.x
- OpenCV
- NumPy

---

# Learning Objectives

This project demonstrates the following Computer Vision concepts:

- Image Loading
- Image Display
- Drawing Shapes
- Image Preprocessing
- Thresholding
- Edge Detection
- Contour Detection
- Image Annotation
- File Handling
- Menu-Driven Application Development

---

# Future Enhancements

- Support for batch image processing.
- Automatic loading of all images from a folder.
- YOLO annotation format export.
- XML and JSON annotation export.
- Keyboard shortcuts for quick operations.
- Image zoom and pan during annotation.
- Multi-class object annotation.

---

# Author

Developed as part of the **Week 2 – Computer Vision & OpenCV Fundamentals** training project.