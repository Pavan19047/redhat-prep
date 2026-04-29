import sys
import platform
from datetime import datetime

print("=" * 60)
print("🎩 Pavan K — Day 1 of Red Hat Prep")
print("=" * 60)
print(f"Running Python: {sys.version.split()[0]}")
print(f"Platform: {platform.platform()}")
print(f"Hostname: {platform.node()}")
print(f"Timestamp: {datetime.now().isoformat()}")

days_until = (datetime(2026, 6, 15) - datetime.now()).days
print(f"\n⏳ Days until Red Hat Day 1: {days_until}")
print(f"📍 You're {7*7 - days_until} days into your prep journey")
print("=" * 60)
