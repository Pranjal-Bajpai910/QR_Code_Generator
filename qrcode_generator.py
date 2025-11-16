import qrcode

# taking the upi id as input 
upi_id = input("Enter your UPI ID = ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

#Defining the payement URL based on the UPI ID and the payment app
#You can modify these urls based on the payement apps you want to support

Phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
Paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#create QRCODE for each payment app
Phonepe_qr=qrcode.make(Phonepe_url)
Paytm_qr = qrcode.make(Paytm_url)
google_pay_qr=qrcode.make(google_pay_url)

#save the generated QR CODE to image file
Phonepe_qr.save('phonepe_qr.png')
Paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

#Display the QR CODE(you needed to install PIL/pillow library)
Phonepe_qr.show()
Paytm_qr.show()
google_pay_qr.show()