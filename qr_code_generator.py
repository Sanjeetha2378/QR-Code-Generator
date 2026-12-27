
import qrcode

print("===== QR CODE GENERATOR =====")

data = input("Enter text or URL: ")

if data.strip():
    qr = qrcode.make(data)
    qr.save("generated_qr.png")

    print("\nQR Code generated successfully!")
    print("File saved as: generated_qr.png")
else:
    print("Please enter some text or URL.")
