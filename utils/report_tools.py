import os
from datetime import datetime

def generate_report(filename, result_text, analysis_type):
    report_filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(report_filename, "w") as f:
        f.write(f"FORGERY DETECTION REPORT\n")
        f.write(f"=========================\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"File Analyzed: {filename}\n")
        f.write(f"Analysis Type: {analysis_type}\n")
        f.write(f"Result: {result_text}\n")
        f.write(f"\nDisclaimer: This is an AI-assisted tool. Results should be verified by a forensic expert.")
    
    return report_filename