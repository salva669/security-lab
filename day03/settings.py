from decouple import config, Csv

SECRET_KEY = config("SECRET_KEY")
DEBUG = config("DEBUG", default=False, cast=bool)
ALLOWED_HOSTS = config("ALLOWED_HOSTS", cast=Csv())

DATABASES = {
	"default": {
		"ENGINE": "django.db.backends.postgresql",
		"NAME": config("DB_NAME"),
		"USER": config("DB_USER"),
		"PASSWORD": config("DB_PASSWORD"),
		"HOST": config("DB_HOST", default="localhost"),
		}
	}

DHIS2_URL = config("DHIS2_URL")
DHIS2_TOKEN = config("DHIS2_TOKEN")
SMS_GATEWAY_API_KEY = config("SMS_GATEWAY_API_KEY")

