import cv2
import os

drawing = False
start_point = (-1, -1)

annotations = []


def mouse_callback(event, x, y, flags, param):

    global drawing
    global start_point
    global annotations

    image = param["image"]

    if event == cv2.EVENT_LBUTTONDOWN:

        drawing = True
        start_point = (x, y)

    elif event == cv2.EVENT_MOUSEMOVE and drawing:

        temp = image.copy()

        cv2.rectangle(
            temp,
            start_point,
            (x, y),
            (0, 255, 0),
            2
        )

        cv2.imshow("Image Annotation", temp)

    elif event == cv2.EVENT_LBUTTONUP:

        drawing = False

        end_point = (x, y)

        cv2.rectangle(
            image,
            start_point,
            end_point,
            (0, 255, 0),
            2
        )

        label = input("\nEnter Product Label : ")

        cv2.putText(
            image,
            label,
            (start_point[0], start_point[1] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        annotations.append(
            {
                "label": label,
                "x1": start_point[0],
                "y1": start_point[1],
                "x2": end_point[0],
                "y2": end_point[1]
            }
        )

        cv2.imshow("Image Annotation", image)


def save_annotations(image_path):

    os.makedirs("annotations", exist_ok=True)

    filename = os.path.basename(image_path)
    name = os.path.splitext(filename)[0]

    annotation_file = os.path.join(
        "annotations",
        f"{name}.txt"
    )

    with open(annotation_file, "w") as file:

        for ann in annotations:

            file.write(
                f"{ann['label']} "
                f"{ann['x1']} "
                f"{ann['y1']} "
                f"{ann['x2']} "
                f"{ann['y2']}\n"
            )

    print("\n✅ Annotation Saved Successfully")
    print(f"Location : {annotation_file}")


def annotate_image(image, image_path):

    global annotations

    annotations = []

    clone = image.copy()

    cv2.namedWindow("Image Annotation")

    cv2.setMouseCallback(
        "Image Annotation",
        mouse_callback,
        {"image": clone}
    )

    print("\n==================================================")
    print("              IMAGE ANNOTATION")
    print("==================================================")
    print("Instructions")
    print("------------------------------------")
    print("Drag Mouse  : Draw Bounding Box")
    print("Press S     : Save")
    print("Press ESC   : Exit")
    print("------------------------------------")

    while True:

        cv2.imshow(
            "Image Annotation",
            clone
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):

            os.makedirs("output", exist_ok=True)

            filename = os.path.basename(image_path)

            output_path = os.path.join(
                "output",
                filename
            )

            cv2.imwrite(
                output_path,
                clone
            )

            print("\n✅ Image Saved Successfully")
            print(f"Location : {output_path}")

            save_annotations(image_path)

            break

        elif key == 27:

            break

    cv2.destroyAllWindows()


def get_annotations():

    return annotations