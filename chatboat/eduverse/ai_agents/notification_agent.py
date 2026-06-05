class NotificationAgent:

    def send_email(self, email, message):

        return {
            "status": "Email Sent",
            "email": email
        }

    def send_sms(self, phone, message):

        return {
            "status": "SMS Sent",
            "phone": phone
        }