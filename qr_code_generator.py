"""
QR Code Generator
Assignment: Hands-On Assignment 2
Description: Generates a QR code image for a given URL using the qrcode library.
"""

import qrcode


def generate_qr_code(url: str, output_file: str = "qr_code.png") -> None:
    """
    Generate a QR code image from a URL and save it to a file.

    Args:
        url (str): The URL to encode in the QR code.
        output_file (str): The filename to save the QR code image (default: qr_code.png).
    """
    # Create a QRCode object with custom settings
    qr = qrcode.QRCode(
        version=1,                          # Controls the size of the QR code (1 = smallest)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction (~30%)
        box_size=10,                        # Size of each box (pixel) in the QR code
        border=4,                           # Thickness of the border (minimum is 4)
    )

    # Add the URL data to the QR code
    qr.add_data(url)
    qr.make(fit=True)   # Automatically adjust version to fit the data

    # Create the QR code image (black on white)
    img = qr.make_image(fill_color="black", back_color="white")

    # Save the image to the specified output file
    img.save(output_file)
    print(f"QR code successfully generated and saved as '{output_file}'")


def main():
    """Main entry point: prompts the user for a URL and generates the QR code."""

    # Prompt the user to enter a URL
    url = input("Enter the URL to generate a QR code for: ").strip()

    # Validate that the user entered something
    if not url:
        print("Error: No URL entered. Please provide a valid URL.")
        return

    # Define the output filename
    output_file = "qr_code.png"

    # Generate the QR code
    generate_qr_code(url, output_file)

    # Display the generated QR code image
    img = qrcode.make(url)
    img.show()  # Opens the image in the default image viewer


if __name__ == "__main__":
    main()

    