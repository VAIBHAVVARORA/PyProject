import qrcode


#taking input
in_URL = input("enter your paymentt id")
 

 #defining upi {gpay , paytm , phonepe}
paytm_url = f'upi://pay?pa={in_URL}&pn=Recipient%20Name&mc=1234'
phonepe_url = f'upi://pay?pa={in_URL}&pn=Recipient%20Name&mc=1234'
gpay_url = f'upi://pay?pa={in_URL}&pn=Recipient%20Name&mc=1234'

#creating QrCode
phonepeQr = qrcode.make(phonepe_url)
paytmQr = qrcode.make(paytm_url)
GpayQr = qrcode.make(gpay_url)

#downloading image as png
phonepeQr.save('phonepeQr.png')
# paytmQr.save('paytmQr.png')
# GpayQr.save('GpayQr.png')

#display qr
phonepeQr.show()
# paytmQr.show()
# GpayQr.show()


