import cv2


def draw_rectangle(image):
    """
    Draw Rectangle
    """

    x1 = int(input("Enter Top Left X : "))
    y1 = int(input("Enter Top Left Y : "))

    x2 = int(input("Enter Bottom Right X : "))
    y2 = int(input("Enter Bottom Right Y : "))

    cv2.rectangle(
        image,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2
    )

    cv2.imshow("Rectangle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def draw_circle(image):
    """
    Draw Circle
    """

    x = int(input("Enter Center X : "))
    y = int(input("Enter Center Y : "))

    radius = int(input("Enter Radius : "))

    cv2.circle(
        image,
        (x, y),
        radius,
        (255, 0, 0),
        2
    )

    cv2.imshow("Circle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def draw_line(image):
    """
    Draw Line
    """

    x1 = int(input("Enter Start X : "))
    y1 = int(input("Enter Start Y : "))

    x2 = int(input("Enter End X : "))
    y2 = int(input("Enter End Y : "))

    cv2.line(
        image,
        (x1, y1),
        (x2, y2),
        (0, 0, 255),
        2
    )

    cv2.imshow("Line", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def draw_text(image):
    """
    Draw Text
    """

    text = input("Enter Text : ")

    x = int(input("Enter X Position : "))
    y = int(input("Enter Y Position : "))

    cv2.putText(
        image,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.imshow("Text", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()