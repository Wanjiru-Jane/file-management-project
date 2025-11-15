#!/usr/bin/env python3
"""
students_report.py
TASK7: Read students.json -> compute averages -> write report.csv
Uses json and csv modules and includes error handling for missing JSON file.
"""

import json
import csv
import sys
from statistics import mean

INPUT_JSON = "students.json"
OUTPUT_CSV = "report.csv"

def compute_averages(students):
    """Return list of dicts with id, name, average (rounded to 2 decimals)."""
    results = []
    for s in students:
        sid = s.get("id", "")
        name = s.get("name", "")
        scores = s.get("scores", [])
        # handle empty scores by treating average as 0.0 (or could skip)
        avg = round(mean(scores), 2) if scores else 0.00
        results.append({"id": sid, "name": name, "average": avg})
    return results

def main():
    try:
        with open(INPUT_JSON, "r", encoding="utf-8") as f:
            students = json.load(f)
    except FileNotFoundError:
        print(f"Error: {INPUT_JSON} not found. Please create {INPUT_JSON} in the same folder.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Failed to parse {INPUT_JSON}: {e}")
        sys.exit(1)

    results = compute_averages(students)
    # sort by average descending
    results_sorted = sorted(results, key=lambda x: x["average"], reverse=True)

    # write CSV
    try:
        with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["id", "name", "average"])
            for r in results_sorted:
                writer.writerow([r["id"], r["name"], f"{r['average']:.2f}"])
        print(f"Report written to {OUTPUT_CSV}")
    except Exception as e:
        print("Error writing CSV:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
