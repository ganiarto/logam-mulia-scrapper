import subprocess
import sys

def run_spider():
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "scrapy",
            "crawl",
            "logam",
            "-O",
            "emas.json"
        ],
        capture_output=True,
        text=True
    )

    if process.returncode != 0:
        raise RuntimeError(process.stderr)

    return True
