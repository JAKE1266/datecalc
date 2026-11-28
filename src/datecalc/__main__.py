"""支持 ``python -m datecalc`` 直接运行。"""

import sys

from datecalc.cli import main

if __name__ == "__main__":
    sys.exit(main())
