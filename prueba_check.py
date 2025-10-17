import imaplib
import email
from email.header import decode_header

# --- Configuration ---
# Use the non-SSL IMAP port you defined in docker-compose.yml
IMAP_SERVER = "localhost"
IMAP_PORT = 3143 

# Credentials for the mailbox you want to check
IMAP_USER = "facturas@localhost"
IMAP_PASS = "odoo_pass" 
# --- End of Configuration ---

try:
    # Connect to the server
    mail = imaplib.IMAP4(IMAP_SERVER, IMAP_PORT)

    # Login to the account
    mail.login(IMAP_USER, IMAP_PASS)

    # Select the inbox to check
    status, messages = mail.select("inbox")

    if status != "OK":
        print(f"Error selecting INBOX: {status}")
        exit()

    total_messages = int(messages[0])
    print(f"📬 Found {total_messages} message(s) in the INBOX for {IMAP_USER}.")
    print("-" * 30)

    # Iterate through all messages
    for i in range(total_messages, 0, -1):
        # Fetch the email message by ID
        res, msg = mail.fetch(str(i), "(RFC822)")
        for response in msg:
            if isinstance(response, tuple):
                # Parse the byte string into a message object
                msg_obj = email.message_from_bytes(response[1])

                # Decode the subject
                subject, encoding = decode_header(msg_obj["Subject"])[0]
                if isinstance(subject, bytes):
                    # if it's a bytes type, decode to str
                    subject = subject.decode(encoding if encoding else "utf-8")

                # Get the sender
                from_ = msg_obj.get("From")
                print(f"  Subject: {subject}")
                print(f"  From: {from_}\n")

except imaplib.IMAP4.error as e:
    print(f"❌ IMAP Error: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    try:
        # Close the connection
        mail.logout()
    except:
        pass