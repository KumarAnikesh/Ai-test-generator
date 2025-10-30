#!/usr/bin/env python3
"""Convert the research paper to PDF"""

try:
    from docx2pdf import convert
    import os

    input_file = '/Users/anikeshkumar/ai-test-generator/AI_Test_Generator_Research_Paper.docx'
    output_file = '/Users/anikeshkumar/ai-test-generator/AI_Test_Generator_Research_Paper.pdf'

    print("Converting DOCX to PDF...")
    convert(input_file, output_file)
    print(f"PDF created successfully: {output_file}")

except Exception as e:
    print(f"Error converting to PDF: {e}")
    print("You can open the DOCX file in Microsoft Word or Google Docs and save as PDF manually.")
