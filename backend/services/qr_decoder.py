import cv2

def decode_qr(image_path):
    img = cv2.imread(image_path)

    if img is None:
        print("❌ Image not loaded")
        return None

    # Convert to grayscale (improves detection)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(gray)

    if bbox is not None and data:
        return data

    # 🔥 Try again with original image (fallback)
    data, bbox, _ = detector.detectAndDecode(img)

    if bbox is not None and data:
        return data

    print("❌ QR not detected")
    return None