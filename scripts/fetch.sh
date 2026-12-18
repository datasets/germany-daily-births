#!/bin/sh
# Download the Destatis "Statistischer Bericht Geburten 2025" workbook into archive/ (frozen snapshot).
# Destatis publishes a new report each summer under a new article number; see README, Upkeep.
set -eu
cd "$(dirname "$0")/../archive"
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o geburten.xlsx \
  "https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Geburten/Publikationen/Downloads-Geburten/statistischer-bericht-geburten-5126104257005.xlsx?__blob=publicationFile&v=3"
shasum -a 256 geburten.xlsx > SHA256SUMS
