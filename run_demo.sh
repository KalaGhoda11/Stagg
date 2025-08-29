#!/bin/bash
set -e
python3 extractor.py
echo "Running extracted payload... (it will prompt you for input)"
python3 extracted_payload.py
