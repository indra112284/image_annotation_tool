import os
import cv2

from drawing_tool import (
    draw_rectangle,
    draw_circle,
    draw_line,
    draw_text
)

from blurring import preprocessing_menu
from threshold import threshold_menu
from edge_detection import edge_detection_menu
from contour import contour_menu
from annotation_tool import annotate_image


# -----------------------------------
# Load Image
# -----------------------------------
def load_image():

    image_path = input("\nEnter Image Path : ").strip()

    if not os.path.exists(image_path):
        print("\n❌ Image Not Found!")
        return None, None

    image = cv2.imread(image_path)

    if image is None:
        print("\n❌ Unable to Read Image!")
        return None, None

    return image, image_path


# -----------------------------------
# Main Application
# -----------------------------------

while True:

    print("\n==================================================")
    print("           RETAIL IMAGE ANNOTATION TOOL")
    print("==================================================")
    print("1. Drawing")
    print("2. Image Preprocessing")
    print("3. Edge Detection")
    print("4. Contours")
    print("5. Image Annotation")
    print("6. Exit")

    choice = input("\nEnter Choice : ")

    if choice == "6":

        print("\nThank You!")
        print("Exiting Application...")
        break

    image, image_path = load_image()

    if image is None:
        continue

    # -----------------------------------
    # Drawing
    # -----------------------------------

    if choice == "1":

        while True:

            print("\n==================================================")
            print("               DRAWING MENU")
            print("==================================================")
            print("1. Rectangle")
            print("2. Circle")
            print("3. Line")
            print("4. Text")
            print("5. Back")

            drawing_choice = input("\nEnter Choice : ")

            if drawing_choice == "1":

                draw_rectangle(image)

            elif drawing_choice == "2":

                draw_circle(image)

            elif drawing_choice == "3":

                draw_line(image)

            elif drawing_choice == "4":

                draw_text(image)

            elif drawing_choice == "5":

                break

            else:

                print("\nInvalid Choice!")

    # -----------------------------------
    # Image Preprocessing
    # -----------------------------------

    elif choice == "2":

        preprocessing_menu(image, image_path)

        while True:

            print("\n==================================================")
            print("             THRESHOLD MENU")
            print("==================================================")
            print("1. Open Threshold Menu")
            print("2. Back")

            threshold_choice = input("\nEnter Choice : ")

            if threshold_choice == "1":

                threshold_menu(image, image_path)

            elif threshold_choice == "2":

                break

            else:

                print("\nInvalid Choice!")

    # -----------------------------------
    # Edge Detection
    # -----------------------------------

    elif choice == "3":

        edge_detection_menu(image, image_path)

    # -----------------------------------
    # Contours
    # -----------------------------------

    elif choice == "4":

        contour_menu(image, image_path)

    # -----------------------------------
    # Image Annotation
    # -----------------------------------

    elif choice == "5":

        annotate_image(image, image_path)

    else:

        print("\nInvalid Choice!")