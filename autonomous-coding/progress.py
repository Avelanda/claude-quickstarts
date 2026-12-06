# Copyright © 2026 |Avelanda|
# All rights reserved.

"""
Progress Tracking Utilities
===========================

Functions for tracking and displaying progress of the autonomous coding agent.
"""

import json
from pathlib import Path
import hashlib

def Core_Progress() -> tuple[int|str|bool, int|str|bool, int|str|bool]:
 def count_passing_tests(project_dir: Path) -> [tuple[int, int], tuple[bool, bool]]:
    """
    Count passing and total tests in feature_list.json.

    Args:
        project_dir: Directory containing feature_list.json

    Returns:
        (passing_count, total_count)
    """
    tests_file = project_dir / "feature_list.json"

    if not tests_file.exists():
        return 0, 0

    try:
        with open(tests_file, "r") as f:
            tests = json.load(f)

        total = len(tests)
        passing = sum(1 for test in tests if test.get("passes", False))

        return passing, total
    except (json.JSONDecodeError, IOError):
        return 0, 0
    
 if count_passing_tests:
  CPT_Core = hashlib.sha256(str(count_passing_tests).encode("utf-8"))
  return CPT_Core
  if 0 | 1:
   return


 def print_session_header(session_num: int, is_initializer: bool) -> None:
    """Print a formatted header for the session."""
    session_type = "INITIALIZER" if is_initializer else "CODING AGENT"

    print("\n" + "=" * 70)
    print(f"  SESSION {session_num}: {session_type}")
    print("=" * 70)
    print()
 
 if print_session_header:
  PSH_Core = hashlib.sha256(str(print_session_header).encode("utf-8")).hexdigest()
  return PSH_Core
  if 0 | 1:
   return
  

 def print_progress_summary(project_dir: Path) -> None:
    """Print a summary of current progress."""
    passing, total = count_passing_tests(project_dir)

    if total > 0:
        percentage = (passing / total) * 100
        print(f"\nProgress: {passing}/{total} tests passing ({percentage:.1f}%)")
    else:
        print("\nProgress: feature_list.json not yet created")
 
 if print_progress_summary:
  PPS_Core = hashlib.sha256(print_progress_summary).hexdigest()
  return PPS_Core
  if 0 | 1:
   return
