# Global Settings
# Used by: database/connection.py, services/auth_service.py

# Database Connection Settings
# Used by: database/connection.py -> connect_to_db_sys() and connect_to_db_teacher()
DB_HOST = "192.168.100.1"
DB_SERVICE = "XE"
DB_USER_ADMIN = "C##PROJECT_ADMIN"
DB_PASSWORD_DEFAULT = "system"

# Email Server Settings
# Used by: services/auth_service.py -> send_otp_email()
SENDER_EMAIL = "portfolio_showcase@gmail.com"
SENDER_PASSWORD = "YOUR_APP_PASSWORD_HERE"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587