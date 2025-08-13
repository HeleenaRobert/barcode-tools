import os
import barcode
from barcode.writer import ImageWriter

def generate_barcode(data: str, output_dir="output", filename="barcode", barcode_format="code128", show_text=True):
    """
    Generates a barcode image from the given string data.

    Args:
        data (str): Data to encode in the barcode.
        output_dir (str): Folder to save the barcode image.
        filename (str): Name of the output image file (without extension).
        barcode_format (str): Type of barcode format (e.g., code128, ean13, upc).
        show_text (bool): Whether to display human-readable text below the barcode.

    Returns:
        str: Path to the saved barcode image.
    """
    os.makedirs(output_dir, exist_ok=True)

    try:
        barcode_class = barcode.get_barcode_class(barcode_format)
    except Exception as e:
        raise ValueError(f"Invalid barcode format '{barcode_format}': {e}")

    writer = ImageWriter()
    barcode_obj = barcode_class(data, writer=writer)
    barcode_obj.default_writer_options['write_text'] = show_text  # Force toggle text visibility

    output_path = os.path.join(output_dir, filename)
    full_path = barcode_obj.save(output_path)

    print(f"[✔] Barcode saved to: {full_path}")
    return full_path

def batch_generate_barcodes(data_list, output_dir="output", barcode_format="code128", show_text=True):
    """
    Generates multiple barcodes from a list of strings or dicts.

    Args:
        data_list (list): List of strings or dictionaries to encode.
        output_dir (str): Output folder.
        barcode_format (str): Type of barcode format.
        show_text (bool): Whether to display human-readable text below the barcodes.
    """
    for i, item in enumerate(data_list, start=1):
        if isinstance(item, dict):
            data = str(item)
        else:
            data = str(item)
        filename = f"barcode_{i}"
        generate_barcode(data, output_dir, filename, barcode_format, show_text)

if __name__ == "__main__":
    print("Choose mode:")
    print("1. Single barcode input")
    print("2. Batch barcode generation")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        data_input = input("Enter data for barcode: ")
        show_text_input = input("Show text below barcode? (y/n): ").strip().lower()
        show_text = show_text_input == 'y'
        generate_barcode(data=data_input, output_dir="output", filename="user_barcode", show_text=show_text)

    elif choice == "2":
        print("Enter multiple lines of barcode data. Type 'END' to finish:")
        batch_data = []
        while True:
            line = input()
            if line.strip().upper() == "END":
                break
            batch_data.append(line.strip())

        show_text_input = input("Show text below barcodes? (y/n): ").strip().lower()
        show_text = show_text_input == 'y'

        batch_generate_barcodes(batch_data, output_dir="output", show_text=show_text)

    else:
        print("Invalid choice.")
