"""Cấu hình pytest: dùng cơ sở dữ liệu tạm, không đụng expenses.db thật."""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("EXPENSE_DB", str(Path(tempfile.mkdtemp()) / "test.db"))
