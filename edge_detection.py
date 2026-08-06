import cv2
import os


def save_image(image, image_path, operation):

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


def canny_edge(image, image_path):

    print("\n==================================================")
    print("               CANNY EDGE DETECTION")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 100, 200)

    cv2.imshow("Canny Edge", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(edges, image_path, "canny")


def sobel_edge(image, image_path):

    print("\n==================================================")
    print("               SOBEL EDGE DETECTION")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    sobel = cv2.Sobel(
        gray,
        cv2.CV_64F,
        1,
        1,
        ksize=3
    )

    cv2.imshow("Sobel Edge", sobel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(sobel, image_path, "sobel")


def laplacian_edge(image, image_path):

    print("\n==================================================")
    print("             LAPLACIAN EDGE DETECTION")
    print("==================================================")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    laplacian = cv2.Laplacian(
        gray,
        cv2.CV_64F
    )

    cv2.imshow("Laplacian Edge", laplacian)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_image(laplacian, image_path, "laplacian")


def edge_detection_menu(image, image_path):

    while True:

        print("\n==================================================")
        print("               EDGE DETECTION MENU")
        print("==================================================")
        print("1. Canny")
        print("2. Sobel")
        print("3. Laplacian")
        print("4. Apply All")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            canny_edge(image, image_path)

        elif choice == "2":

            sobel_edge(image, image_path)

        elif choice == "3":

            laplacian_edge(image, image_path)

        elif choice == "4":

            canny_edge(image, image_path)
            sobel_edge(image, image_path)
            laplacian_edge(image, image_path)

        elif choice == "5":

            break

        else:

            print("\nInvalid Choice!")