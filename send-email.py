import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(to_email, subject, body):
    # Your Outlook credentials
    from_email = 'your_email@outlook.com'  # Replace with your Outlook email
    password = 'your_password'  # Replace with your Outlook password

    # Create the email
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject

    # Attach the body with the msg instance
    msg.attach(MIMEText(body, 'plain'))

    try:
        # Set up the server
        server = smtplib.SMTP('smtp.office365.com', 587)  # For Outlook.com
        server.starttls()  # Upgrade the connection to a secure encrypted SSL/TLS connection

        # Login to your account
        server.login(from_email, password)

        # Send the email
        server.send_message(msg)
        print("Email sent successfully!")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # Close the server connection
        server.quit()

# Example usage
send_email('recipient@example.com', 'Test Subject', 'This is a test email body.')