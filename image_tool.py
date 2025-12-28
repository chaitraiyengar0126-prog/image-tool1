from PIL import Image
import matplotlib.pyplot as plt

def image_tool():
    path = input("Enter image path: ")
    img = Image.open(path)

    plt.imshow(img)
    plt.axis("off")
    plt.title("Original Image")
    plt.show()

    while True:
        print("\n--- IMAGE MANIPULATION TOOL ---")
        print("1. Resize")
        print("2. Rotate")
        print("3. Grayscale")
        print("4. Flip")
        print("5. Show Current Image")
        print("6. Save & Exit")

        ch = input("Enter choice: ")

        if ch == '1':
            w = int(input("Width: "))
            h = int(input("Height: "))
            img = img.resize((w, h))

        elif ch == '2':
            angle = int(input("Angle: "))
            img = img.rotate(angle, expand=True)

        elif ch == '3':
            img = img.convert("L")

        elif ch == '4':
            print("1. Horizontal\n2. Vertical")
            f = input("Choose: ")
            if f == '1':
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            else:
                img = img.transpose(Image.FLIP_TOP_BOTTOM)

        elif ch == '5':
            pass

        elif ch == '6':
            out = input("Save as (example: output.png): ")
            img.save(out)
            print("Saved successfully!")
            break

        else:
            print("Invalid choice")

        plt.imshow(img)
        plt.axis("off")
        plt.title("Updated Image")
        plt.show()

image_tool()
