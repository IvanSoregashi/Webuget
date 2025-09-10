import sys
import logging
import structlog
from pathlib import Path
from logging.handlers import RotatingFileHandler
from structlog.processors import (
    CallsiteParameter,
    CallsiteParameterAdder,
    TimeStamper,
    JSONRenderer,
    format_exc_info,
)
from structlog.stdlib import (
    filter_by_level,
    add_logger_name,
    add_log_level,
    ProcessorFormatter,
    LoggerFactory,
    BoundLogger,
)


def setup_logging(
    log_level: int = logging.INFO,
    log_console: bool = True,
    log_file: bool = True,
    timestamp_fmt: str = "iso",
):
    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.setLevel(log_level)

    processors = [
        filter_by_level,
        add_logger_name,
        add_log_level,
        CallsiteParameterAdder(
            [
                CallsiteParameter.MODULE,
                CallsiteParameter.FUNC_NAME,
                CallsiteParameter.LINENO,
            ]
        ),
        ProcessorFormatter.wrap_for_formatter,
    ]

    structlog.configure(
        processors=processors,
        context_class=dict,
        logger_factory=LoggerFactory(),
        wrapper_class=BoundLogger,
        cache_logger_on_first_use=True,
    )

    if log_console and sys.stderr.isatty():
        from webuget.config.logging_console_renderer import console_renderer

        console_processors = [
            ProcessorFormatter.remove_processors_meta,
            TimeStamper(fmt="%H:%M:%S", utc=False),
            console_renderer,
        ]
        console_foreign_chain = [
            add_logger_name,
            add_log_level,
        ]
        formatter = ProcessorFormatter(processors=console_processors, foreign_pre_chain=console_foreign_chain)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        root_logger.addHandler(console_handler)

    if log_file:
        file_processors = [
            ProcessorFormatter.remove_processors_meta,
            TimeStamper(fmt=timestamp_fmt),
            format_exc_info,
            # EventRenamer("msg"),
            # dict_tracebacks,
            # JSONRenderer(serializer=orjson.dumps),
            JSONRenderer(),
        ]
        # Note that orjson generates bytes not strings
        # logger_factory=structlog.BytesLoggerFactory()  # for outputting JSON to console
        # logger_factory=structlog.BytesLoggerFactory(file=open("output.log", "ab"),)  # for outputting JSON to file

        file_foreign_chain = [
            add_logger_name,
            add_log_level,
        ]
        formatter = ProcessorFormatter(processors=file_processors, foreign_pre_chain=file_foreign_chain)
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)

        file_handler = RotatingFileHandler("logs/app.log", maxBytes=10 * 1024 * 1024, backupCount=5)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)

    for name in ("uvicorn", "uvicorn.error", "uvicorn.access", "fastapi", "starlette"):
        lg = logging.getLogger(name)
        lg.handlers.clear()
        lg.propagate = True
