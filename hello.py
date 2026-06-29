#!/usr/bin/env python3
import sys
from datetime import datetime

name = sys.argv[1]

print("Hello", name + ", right now the time is", datetime.now().astimezone())
