import re
import tempfile
from pathlib import Path

temp_dir = tempfile.gettempdir()
file_path = Path(temp_dir) / "darkweb2017-top10000.txt"

with file_path.open() as f:
    for password in f:
        password = password.strip()

        if len(password) < 12:
            continue

        if len(re.findall(r'[a-z]', password)) < 1:
            continue

        if len(re.findall(r'[A-Z]', password)) < 1:
            continue

        if len(re.findall(r'[0-9]', password)) < 1:
            continue

        print(password)
