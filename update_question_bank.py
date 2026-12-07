#!/usr/bin/env python3
"""Adds the questions tpa's bank holds that this repo's bank files lack.

scrape_question_bank.py writes <bank>-question-bank-{content,meta}.json from
College Board's API. Those files go stale as College Board adds questions, and
tpa's own bank (tpa/client/src/data/{math,reading}-question-bank.json, rebuilt
nightly from tpa's database and pulled by tpa/scripts/pull_qbank_json.sh) is
the earliest place a new question's id shows up. This takes the ids in tpa's
bank that are missing here and scrapes just those, keeping everything already
in the files.

Why not copy tpa's records instead: they differ from the scraped ones on
questions both hold (math figures converted to MathML, corrected answer keys),
so copying would silently change worksheets already generated. Scraping the
new ids only leaves every existing record exactly as it was.

Only NEW ids are added. A question College Board edits later keeps the version
already here; re-scrape it by hand with scrape_question_bank.py --ids.

Usage:
    python3 update_question_bank.py             # scrape what is missing
    python3 update_question_bank.py --dry-run   # list what is missing, change nothing

tpa's data defaults to ../tpa/client/src/data; --tpa-data or $QBANK_TPA_DATA
points elsewhere.
"""

import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TPA_DATA = os.path.join(os.path.dirname(HERE), 'tpa', 'client', 'src', 'data')

# scraper --section -> bank file prefix, on both sides
SECTIONS = {'math': 'math', 'rw': 'reading'}

# College Board question ids are 8 lowercase hex characters. tpa's bank also
# holds practice-test-only questions with ids that are not (never a College
# Board id), which the scraper could not find.
COLLEGE_BOARD_ID = re.compile(r'^[0-9a-f]{8}$')


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def missing_ids(prefix, tpa_data, here=HERE):
    """Ids in tpa's bank for one section that this repo's files do not hold."""
    tpa = load(os.path.join(tpa_data, f'{prefix}-question-bank.json'))
    have = set()
    for kind in ('content', 'meta'):
        path = os.path.join(here, f'{prefix}-question-bank-{kind}.json')
        if os.path.exists(path):
            have |= set(load(path))
    return sorted(i for i in tpa if COLLEGE_BOARD_ID.match(i) and i not in have)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--tpa-data', default=os.environ.get('QBANK_TPA_DATA') or DEFAULT_TPA_DATA)
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    # One run at a time: tpa's pull starts this in the background, and a second
    # scrape rewriting the same files halfway through the first would lose rows.
    lock = open(os.path.join(tempfile.gettempdir(), 'zamaton-update-question-bank.lock'), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print('another update is already running')
        return 0

    status = 0
    for section, prefix in SECTIONS.items():
        ids = missing_ids(prefix, args.tpa_data)
        print(f'{section}: {len(ids)} to add' + (f' ({", ".join(ids[:5])}{" ..." if len(ids) > 5 else ""})' if ids else ''))
        if not ids or args.dry_run:
            continue
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f:
            f.write('\n'.join(ids) + '\n')
        try:
            # --resume is what keeps the existing questions: without it the
            # scraper writes only the requested ids over both files.
            status |= subprocess.run(
                [sys.executable, os.path.join(HERE, 'scrape_question_bank.py'),
                 '--section', section, '--ids-file', f.name, '--resume'],
                cwd=HERE).returncode
        finally:
            os.unlink(f.name)
    return status


if __name__ == '__main__':
    sys.exit(main())
