from typing import cast
import structlog
from structlog.dev import (
    ConsoleRenderer,
    Column,
    KeyValueColumnFormatter,
    _ColorfulStyles as styles,
)


class LogLevelColumnFormatter:
    level_styles: dict[str, str] | None
    reset_style: str
    width: int

    def __init__(
        self,
        level_styles: dict[str, str],
        reset_style: str,
        width: int | None = None,
    ) -> None:
        self.level_styles = level_styles
        if level_styles:
            self.width = width
            self.reset_style = reset_style
        else:
            self.width = 0
            self.reset_style = ""

    def __call__(self, key: str, value: object) -> str:
        level = cast(str, value)
        style = "" if self.level_styles is None else self.level_styles.get(level, "")

        return f"[{style}{structlog.dev._pad(level, self.width)}{self.reset_style}]"


timestamp_formatter = KeyValueColumnFormatter(
    key_style=None,
    value_style=styles.timestamp,
    reset_style=styles.reset,
    value_repr=str,
    prefix="[",
    postfix="]",
)

logger_name_formatter = KeyValueColumnFormatter(
    key_style=None,
    value_style=styles.bright + styles.logger_name,
    reset_style=styles.reset,
    value_repr=str,
    prefix="[",
    postfix="]",
    width=13,
)

level_formatter = LogLevelColumnFormatter(
    level_styles=ConsoleRenderer.get_default_level_styles(),
    reset_style=styles.reset,
    width=5,
)

event_formatter = KeyValueColumnFormatter(
    key_style=None,
    value_style=styles.bright,
    reset_style=styles.reset,
    value_repr=str,
    width=40,
)

default_column_formatter = KeyValueColumnFormatter(
    styles.kv_key,
    styles.kv_value,
    styles.reset,
    value_repr=str,
    width=0,
)

timestamp_column = Column(
    key="timestamp",
    formatter=timestamp_formatter,
)
logger_column = Column(
    key="logger",
    formatter=logger_name_formatter,
)
logger_name_column = Column(
    key="logger_name",
    formatter=logger_name_formatter,
)
level_column = Column(
    key="level",
    formatter=level_formatter,
)
event_column = Column(
    key="event",
    formatter=event_formatter,
)
default_column = Column(
    key="",
    formatter=default_column_formatter,
)

columns = [
    timestamp_column,
    logger_column,
    logger_name_column,
    level_column,
    event_column,
    default_column,
]

console_renderer = structlog.dev.ConsoleRenderer(columns=columns)
