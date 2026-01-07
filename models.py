import os
from dotenv import load_dotenv
SQLALCHEMY_DATABASE_URI='sqlite:///gate_way.db'
SQLALCHEMY_TRACK_MODIFICATIONS=False
MAIL_SERVER='smtp.gmail.com'  #we use our college official mail
MAIL_PORT=587                 # i uses the 587 port(TLS-transport layer secuity) and there is an alternate port is 465(ssl-secure socket layer)
MAIL_USE_TLS=True             # this is for enables TLS for encrypting emails
MAIL_USERNAME= os.environ.get('MAIL_USERNAME')              # i used a environmental varible for all 3 
MAIL_PASSWORD= os.environ.get('MAIL_PASSWORD')
MAIL_DEFAULT_SENDER= os.environ.get('MAIL_DEFAULT_SENDER')
ADMIN_EMAIL = os.getenv('ADMIN_EMAIL')
SECRET_KEY = "your_secret_key_here"