#!/bin/bash
set -e                    # stop at the first command that fails
cd "$(dirname "$0")"      # run from the script's own folder

python3 scrapper.py
python3 data_handler.py
python3 -m streamlit run app.py