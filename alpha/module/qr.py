import qrcode #pip install qrcode

# qr=qrcode.make("Hi , I m sujan thadarai")
# qr.save("sujan.png")


# pip install pillow
qrlink=input("Enter your data")
qr=qrcode.QRCode(version=1,box_size=40,border=4)
qr.add_data("https://www.facebook.com/sujan.thadarai")
qr.make(fit=True)
q=qr.make_image(fill_color="blue",back_color="yellow")
q.save("sujan.png")
