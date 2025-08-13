import cv2
from pyzbar.pyzbar import decode

def scan_barcode_from_webcam():
    """
    Scans barcodes in real-time using the webcam and prints decoded data once per unique detection.
    Press 'q' to quit the webcam view.
    """
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[✘] Could not access the webcam.")
        return

    print("[📷] Scanning... Press 'q' to quit.")
    seen_barcodes = set()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[✘] Failed to grab frame from webcam.")
            break

        try:
            decoded_objects = decode(frame)
        except Exception:
            print("[!] Decoding error: broken or corrupted barcode")
            continue

        for obj in decoded_objects:
            try:
                data = obj.data.decode("utf-8")
            except Exception:
                print("[!] Decoding error: unreadable barcode data")
                continue

            if data not in seen_barcodes:
                print(f"[✔] {data} (Type: {obj.type})")
                seen_barcodes.add(data)

            points = obj.polygon
            pts = [(pt.x, pt.y) for pt in points]
            pts.append(pts[0])  # close the polygon
            for i in range(len(pts) - 1):
                cv2.line(frame, pts[i], pts[i + 1], (0, 255, 0), 2)

        cv2.imshow("Barcode Scanner", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    scan_barcode_from_webcam()
