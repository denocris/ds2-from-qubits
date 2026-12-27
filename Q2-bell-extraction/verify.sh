#!/bin/sh
# Appendix F interface.
set -eu
cd "$(dirname "$0")"
case "$#" in
  0) exec "${PYTHON:-python3}" verification/reproduce.py --quick ;;
  1) if [ "$1" = "--full" ]; then exec "${PYTHON:-python3}" verification/reproduce.py; fi ;;
esac
echo "Usage: sh verify.sh [--full]" >&2
exit 2
