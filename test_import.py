import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
import django
django.setup()

try:
    from stocksummary import serializers
    print("Serializers imported successfully")
    print(dir(serializers))
except Exception as e:
    print(f"Error importing serializers: {e}")
    import traceback
    traceback.print_exc()