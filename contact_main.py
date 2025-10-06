import re
from pyscript import when, Element

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

@when("click", "#submit-contact")
def send_message(event):
    name = Element("contact_name").value.strip()
    email = Element("contact_email").value.strip()
    message = Element("contact_message").value.strip()

    if not name or not email or not message:
        Element("contact-response").write(
            "<span style='color:red;'>Please fill in all fields.</span>"
        )
        return

    if not validate_email(email):
        Element("contact-response").write(
            "<span style='color:red;'>Please enter a valid email address.</span>"
        )
        return

    Element("contact-response").write(
        f"<b>Your message:</b> \"{message}\" <br><br>"
        "Message received! Thank you for messaging!"
    )
