# from django.apps import AppConfig
import logging
logger = logging.getLogger(__name__)

# class AppConfig(AppConfig):
#     default_auto_field = 'django.db.models.BigAutoField'
#     name = 'app'

#     def ready(self):
#         from .schedular import start_scheduler
#         logger.info("Starting scheduler...")
#         start_scheduler()
#         logger.info("Scheduler started.")
from django.apps import AppConfig
import threading
import os

class myAppConfig(AppConfig):
    name = 'app'

    def ready(self):
        # Avoid starting the thread twice by checking if the server is running with auto-reload
        if os.environ.get('RUN_MAIN', None) != 'true':
            thread = threading.Thread(target=self.your_infinite_loop)
            thread.daemon = True
            thread.start()

    def your_infinite_loop(self):
        while True:
            from .views import check_ss
            print()
            logger.info("Running snapshot check...")
            check_ss()
            import time
            print()
            time.sleep(60)
