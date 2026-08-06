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


def detect_contours(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, threshold = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY
    )

    contours, _ = cv2.findContours(
        threshold,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    return contours


def draw_contours(image, image_path):

    print("\n==================================================")
    print("                DRAW CONTOURS")
    print("==================================================")

    output = image.copy()

    contours = detect_contours(image)

    cv2.drawContours(
        output,
        contours,
        -1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Contours", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(output, image_path, "contours")


def contour_information(image):

    print("\n==================================================")
    print("              DETECT CONTOURS")
    print("==================================================")

    contours = detect_contours(image)

    print(f"\nTotal Contours Detected : {len(contours)}")


def contour_menu(image, image_path):

    while True:

        print("\n==================================================")
        print("                 CONTOUR MENU")
        print("==================================================")
        print("1. Detect Contours")
        print("2. Draw Contours")
        print("3. Apply All")
        print("4. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            contour_information(image)

        elif choice == "2":

            draw_contours(image, image_path)

        elif choice == "3":

            contour_information(image)
            draw_contours(image, image_path)

        elif choice == "4":

            break

        else:

            print("\nInvalid Choice!")