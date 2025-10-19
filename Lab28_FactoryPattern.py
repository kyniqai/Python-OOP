# Lab28_FactoryPattern.py
# Title: Factory Pattern
# Purpose: Demonstrate the Factory design pattern to create objects without exposing the instantiation logic.
# Every line includes comments to explain how the pattern works.

# Define classes for different types of notifications.
class EmailNotification:
    # Method to send an email notification
    def notify(self):
        # Print email notification message
        print("Sending email notification")

class SMSNotification:
    # Method to send an SMS notification
    def notify(self):
        # Print SMS notification message
        print("Sending SMS notification")

# Factory class to generate notification objects based on type
class NotificationFactory:
    # Static method to create a notification object
    @staticmethod
    def create_notification(notification_type):
        # Check notification type and return appropriate instance
        if notification_type == "EMAIL":
            # Return an instance of EmailNotification
            return EmailNotification()
        elif notification_type == "SMS":
            # Return an instance of SMSNotification
            return SMSNotification()
        else:
            # Raise error if notification type is not supported
            raise ValueError("Unsupported notification type")

# Use the factory to create an email notification and send it
notification = NotificationFactory.create_notification("EMAIL")
notification.notify()

# Use the factory to create an SMS notification and send it
notification = NotificationFactory.create_notification("SMS")
notification.notify()