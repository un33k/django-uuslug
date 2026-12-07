DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    },
}
SECRET_KEY = 'un33k'
INSTALLED_APPS = ['uuslug']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
USE_TZ = True
