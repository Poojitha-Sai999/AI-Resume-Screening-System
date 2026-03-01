from src.bias_detector import (
    detect_sensitive_terms,
    anonymize_resume,
    bias_warning_report,
)

sample_resume = """
Rohan Sharma
IIT Hyderabad
Male candidate from Hyderabad.
Born in 2001.
"""

found = detect_sensitive_terms(sample_resume)

print("FOUND:", found)

print("\nWARNINGS:")
for w in bias_warning_report(found):
    print("-", w)

masked = anonymize_resume(sample_resume)

print("\nMASKED VERSION:\n", masked)
