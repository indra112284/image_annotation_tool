import cv2
import os


def save_image(image, image_path, operation):
    """
    Save processed image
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


def binary_threshold(image, image_path):

    print("\n==================================================")
    print("              BINARY THRESHOLD")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, output = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY
    )

    cv2.imshow("Binary Threshold", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "binary")


def adaptive_threshold(image, image_path):

    print("\n==================================================")
    print("            ADAPTIVE THRESHOLD")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    output = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    cv2.imshow("Adaptive Threshold", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "adaptive")


def otsu_threshold(image, image_path):

    print("\n==================================================")
    print("               OTSU THRESHOLD")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, output = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    cv2.imshow("Otsu Threshold", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "otsu")


def threshold_menu(image, image_path):

    while True:

        print("\n==================================================")
        print("              THRESHOLD MENU")
        print("==================================================")
        print("1. Binary Threshold")
        print("2. Adaptive Threshold")
        print("3. Otsu Threshold")
        print("4. Apply All")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            binary_threshold(image, image_path)

        elif choice == "2":

            adaptive_threshold(image, image_path)

        elif choice == "3":

            otsu_threshold(image, image_path)

        elif choice == "4":

            binary_threshold(image, image_path)
            adaptive_threshold(image, image_path)
            otsu_threshold(image, image_path)

        elif choice == "5":

            break

        else:

            print("\nInvalid Choice!")