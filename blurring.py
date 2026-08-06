import cv2
import os


def save_image(image, image_path, operation):
    """
    Save processed image to output folder.
    """

    os.makedirs("output", exist_ok=True)

    filename = os.path.basename(image_path)
    name, ext = os.path.splitext(filename)

    output_path = os.path.join(
        "output",
        f"{name}_{operation}{ext}"
    )

    cv2.imwrite(output_path, image)

    print("\n✅ Image Saved Successfully")
    print(f"Location : {output_path}")


def average_blur(image, image_path):

    print("\n==================================================")
    print("                 AVERAGE BLUR")
    print("==================================================")

    output = cv2.blur(image, (5, 5))

    cv2.imshow("Average Blur", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "average_blur")


def gaussian_blur(image, image_path):

    print("\n==================================================")
    print("                GAUSSIAN BLUR")
    print("==================================================")

    output = cv2.GaussianBlur(image, (5, 5), 0)

    cv2.imshow("Gaussian Blur", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "gaussian_blur")


def median_blur(image, image_path):

    print("\n==================================================")
    print("                 MEDIAN BLUR")
    print("==================================================")

    output = cv2.medianBlur(image, 5)

    cv2.imshow("Median Blur", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "median_blur")


def preprocessing_menu(image, image_path):

    while True:

        print("\n==================================================")
        print("          IMAGE PREPROCESSING MENU")
        print("==================================================")
        print("1. Average Blur")
        print("2. Gaussian Blur")
        print("3. Median Blur")
        print("4. Apply All")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            average_blur(image, image_path)

        elif choice == "2":

            gaussian_blur(image, image_path)

        elif choice == "3":

            median_blur(image, image_path)

        elif choice == "4":

            average_blur(image, image_path)
            gaussian_blur(image, image_path)
            median_blur(image, image_path)

        elif choice == "5":

            break

        else:

            print("\nInvalid Choice!")