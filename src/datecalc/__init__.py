"""datecalc —— 零依赖的日期计算命令行工具。

::

    from datecalc import parse_date, add, diff_days, workdays_between

    add(parse_date("2026-01-31"), months=1)   # 2026-02-28(钳位)
"""

from datecalc.core.dates import (WEEKDAY_NAMES, add, diff_days, is_workday,
                                 next_workday, parse_date, parse_duration,
                                 today, weekday_name, workdays_between)

__version__ = "1.0.0"

__all__ = ["parse_date", "parse_duration", "add", "diff_days",
           "workdays_between", "is_workday", "next_workday", "weekday_name",
           "today", "WEEKDAY_NAMES", "__version__"]
