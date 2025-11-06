while True:
    while True:
        width = input("Width: ").strip()
        height = input("Height: ").strip()

        if width.isdigit() and height.isdigit():
            if int(width) >= 0 and int(height) >= 0:
                break

        print("Enter valid numbers (0 or greater)")

    width = int(width)
    height = int(height)

    print("Area: ",(width * height))
    print("Perimeter: ",(2 * (width + height)))

    again = input("Press enter to continue, anything else to stop: ")
    if again != "":
        break
