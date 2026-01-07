import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

gmail = os.getenv('EMAIL')
passwo = os.getenv('PASSWORD')

connection = smtplib.SMTP('smtp.gmail.com',587)

connection.starttls()


def gmail_transfer(to_gmail, name, text_data):
    
    connection.login(user=gmail,password=passwo)

    connection.sendmail(from_addr=gmail, to_addrs=to_gmail, msg=f"Subject: Hi {name} , Here is your report from \n\n {text_data} ")

    connection.close()




































