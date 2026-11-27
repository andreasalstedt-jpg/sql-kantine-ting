import sys
import site
import os

site.addsitedir('/var/www/andihhh/env/lib/python3.13/site-packages')

sys.path.insert(0, '/var/www/andihhh')

os.chdir('/var/www/andihhh')

os.environ['VIRTUAL_ENV'] = '/var/www/andihhh/env'
os.environ['PATH'] = '/var/www/andihhh/env/bin:' + os.environ['PATH']

from app import app as application
