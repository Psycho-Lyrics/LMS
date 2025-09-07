import os
import logging
import datetime

from .utils import get_root_path

from logging.handlers import TimedRotatingFileHandler

def get_time():
	return datetime.datetime.now().strftime('%Y-%m-%d')


def make_handler(file_dir: str, file_name, file_amount: int, level: int):
	"""Создаёт и возвращает обработчик для логера"""

	handler = TimedRotatingFileHandler(
		filename=os.path.join(file_dir, f"{file_name}-{get_time()}.log"),
		when='midnight',
		interval=1,
		backupCount= file_amount,
		encoding='utf-8',
	)
	handler.setLevel(level)
	return handler


class LogSetup(object):
	"""Запускает конфигурацию для логера"""

	# Определение маршрутов к директориям логов
	LOG_DIR = get_root_path() / "logs"

	INFO_DIR = os.path.join(LOG_DIR, 'info')
	WARNING_DIR = os.path.join(LOG_DIR, 'warning')
	ERROR_DIR = os.path.join(LOG_DIR, 'error')
	CRITICAL_DIR = os.path.join(LOG_DIR, 'critical')


	def __init__(self):
		self.init_logger()
		self.make_log_dirs()
		self.init_handlers()
		self.init_formatters()
		self.set_handlers()


	def init_logger(self):
		"""Определение конфигурации логера"""
		self.app_logger = logging.getLogger('lms')
		self.app_logger.setLevel(logging.DEBUG)
		self.app_logger.propagate = False  # Отключаем передачу сообщений родительским логгерам


	def make_log_dirs(self):
		"""Создание директорий для уровней логов"""

		os.makedirs(self.LOG_DIR, exist_ok=True)
		os.makedirs(self.INFO_DIR, exist_ok=True)
		os.makedirs(self.WARNING_DIR, exist_ok=True)
		os.makedirs(self.ERROR_DIR, exist_ok=True)
		os.makedirs(self.CRITICAL_DIR, exist_ok=True)


	def init_handlers(self):
		"""Определение конфигурации хендлеров"""
		self.console_handler = logging.StreamHandler()
		self.console_handler.setLevel(logging.INFO)

		self.all_handler = make_handler(self.LOG_DIR, 'ALL', 5, logging.DEBUG) # Определяем обработчик всех логов
		self.info_handler = make_handler(self.INFO_DIR, 'INFO', 5, logging.INFO) # INFO
		self.warning_handler = make_handler(self.WARNING_DIR, 'WARNING', 5, logging.WARNING) # WARNING
		self.error_handler = make_handler(self.ERROR_DIR, 'ERROR', 5, logging.ERROR) # ERROR
		self.critical_handler = make_handler(self.CRITICAL_DIR, 'CRITICAL', 5, logging.CRITICAL) #CRITICAL

	def set_handlers(self):
		"""Связывает хендлеры с форматтерами"""

		# Присваивает форматирование хендлерам
		self.console_handler.setFormatter(self.console_formatter)

		self.all_handler.setFormatter(self.formatter)
		self.info_handler.setFormatter(self.formatter)
		self.warning_handler.setFormatter(self.formatter)
		self.error_handler.setFormatter(self.formatter)
		self.critical_handler.setFormatter(self.formatter)

		# Связывает хендлеры с форматированием
		self.app_logger.addHandler(self.console_handler)

		self.app_logger.addHandler(self.all_handler)
		self.app_logger.addHandler(self.info_handler)
		self.app_logger.addHandler(self.warning_handler)
		self.app_logger.addHandler(self.error_handler)
		self.app_logger.addHandler(self.critical_handler)


	def init_formatters(self):
		"""Регистрирует форматтеры для хендлеров"""

		self.console_formatter = logging.Formatter(
			fmt='%(filename)s - %(lineno)d - %(message)s',
		)
		self.formatter = logging.Formatter(
			fmt='%(asctime)s - %(name)s - %(levelname)s - %(filename)s - %(lineno)d: %(message)s'
		)
