#!/usr/bin/env python3
"""Command-line wrapper for the bundled 35 U.S.C. 112(b) claims analyzer.

Stdlib only. Reads claims text from a file (or stdin) and prints a report.

Usage:
    python3 analyze_claims.py claims.txt
    python3 analyze_claims.py claims.txt --antecedent      # also run the low-confidence antecedent check
    python3 analyze_claims.py claims.txt --format json
    cat claims.txt | python3 analyze_claims.py -
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze patent claims for 112(b) issues.")
    parser.add_argument("path", help="claims text file, or - for stdin")
    parser.add_argument("--antecedent", action="store_true",
                        help="enable the pattern-based antecedent-basis check (LOW confidence)")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()

    if args.antecedent:
        os.environ["PATENT_ENABLE_ANTECEDENT_CHECK"] = "1"

    from claims_analyzer import ClaimsAnalyzer  # imported after the env var is set

    text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
    report = ClaimsAnalyzer().analyze_claims(text)

    if args.format == "json":
        print(json.dumps(report, indent=2))
        return 0

    print("CLAIMS ANALYSIS REPORT (automated pass)")
    print(f"Claims: {report.get('claim_count')} "
          f"({report.get('independent_count')} independent, {report.get('dependent_count')} dependent)")
    print(f"Score (checks run only): {report.get('compliance_score')}")
    print(f"Checks run: {', '.join(report.get('checks_run', []))}")
    for skipped in report.get("checks_skipped", []):
        print(f"Skipped: {skipped.get('check')} ({skipped.get('reason')})")
    print(report.get("summary", ""))
    for issue in report.get("issues", []):
        print(f"\n[{issue['severity']}] Claim {issue['claim']} ({issue['location']}): {issue['type']}")
        if issue.get("term"):
            print(f"  Term: {issue['term']}")
        print(f"  Problem: {issue['problem']}")
        print(f"  Fix: {issue['fix']}")
        print(f"  {issue.get('mpep', '')}  confidence={issue.get('confidence', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
