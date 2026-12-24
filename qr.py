import qrcode
url=input("Enter URL:").strip()
file_path = 'qrcode.png'
qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()
img.save(file_path)
print(f"QR code saved to {file_path}")
print("QR code generated successfully.")

