#!/usr/bin/env python3
"""
Convert Markdown report to PDF
"""

import os
from pathlib import Path

def markdown_to_pdf():
    """Convert PROJECT_REPORT.md to PDF"""
    
    input_file = "PROJECT_REPORT.md"
    output_file = "PROJECT_REPORT.pdf"
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found")
        return False
    
    try:
        # Try using markdown2 with HTML conversion
        import subprocess
        
        # First convert markdown to HTML
        html_file = "PROJECT_REPORT.html"
        cmd = f'markdown2 -x tables "{input_file}" -o "{html_file}"'
        
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode != 0:
            print("Trying alternative: Using pypandoc...")
            try:
                import pypandoc
                pypandoc.convert_file(input_file, 'pdf', outputfile=output_file)
                print(f"✅ Successfully converted to {output_file}")
                return True
            except:
                print("Trying HTML-based conversion...")
                # Create HTML file manually
                with open(input_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Simple markdown to HTML conversion
                html_content = convert_md_to_html(content)
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                # Convert HTML to PDF using weasyprint
                try:
                    from weasyprint import HTML
                    HTML(html_file).write_pdf(output_file)
                    print(f"✅ Successfully converted to {output_file}")
                    os.remove(html_file)
                    return True
                except ImportError:
                    print("⚠️ weasyprint not available, trying reportlab...")
                    try:
                        from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak, Spacer
                        from reportlab.lib.pagesizes import letter, A4
                        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
                        from reportlab.lib.units import inch
                        
                        doc = SimpleDocTemplate(output_file, pagesize=A4)
                        elements = []
                        styles = getSampleStyleSheet()
                        
                        with open(input_file, 'r', encoding='utf-8') as f:
                            lines = f.readlines()
                        
                        for line in lines:
                            if line.startswith('# '):
                                elements.append(Paragraph(line.replace('# ', ''), styles['Heading1']))
                                elements.append(Spacer(1, 0.3*inch))
                            elif line.startswith('## '):
                                elements.append(Paragraph(line.replace('## ', ''), styles['Heading2']))
                                elements.append(Spacer(1, 0.2*inch))
                            elif line.startswith('### '):
                                elements.append(Paragraph(line.replace('### ', ''), styles['Heading3']))
                                elements.append(Spacer(1, 0.1*inch))
                            elif line.strip():
                                elements.append(Paragraph(line.strip(), styles['Normal']))
                                elements.append(Spacer(1, 0.1*inch))
                        
                        doc.build(elements)
                        print(f"✅ Successfully converted to {output_file}")
                        return True
                    except Exception as e:
                        print(f"Error with reportlab: {e}")
                        return False
        else:
            # Successfully created HTML, now convert to PDF
            try:
                from weasyprint import HTML
                HTML(html_file).write_pdf(output_file)
                os.remove(html_file)
                print(f"✅ Successfully converted to {output_file}")
                return True
            except:
                print(f"✅ HTML file created at {html_file}")
                print(f"You can convert it to PDF using an online converter or a PDF tool")
                return True
                
    except Exception as e:
        print(f"Error: {e}")
        return False

def convert_md_to_html(markdown_text):
    """Simple markdown to HTML conversion"""
    import re
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Autonomous Research Agent - Project Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; max-width: 900px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #1a73e8; border-bottom: 3px solid #1a73e8; padding-bottom: 10px; }}
        h2 {{ color: #1a73e8; margin-top: 30px; }}
        h3 {{ color: #4285f4; }}
        table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
        code {{ background-color: #f4f4f4; padding: 2px 5px; border-radius: 3px; font-family: 'Courier New'; }}
        pre {{ background-color: #f4f4f4; padding: 15px; border-radius: 5px; overflow-x: auto; }}
        .toc {{ background-color: #f9f9f9; border-left: 4px solid #1a73e8; padding: 15px; margin: 20px 0; }}
        .status-good {{ color: green; }}
        .status-bad {{ color: red; }}
    </style>
</head>
<body>
"""
    
    # Convert markdown to HTML
    lines = markdown_text.split('\n')
    for line in lines:
        if line.startswith('# '):
            html += f"<h1>{line.replace('# ', '')}</h1>\n"
        elif line.startswith('## '):
            html += f"<h2>{line.replace('## ', '')}</h2>\n"
        elif line.startswith('### '):
            html += f"<h3>{line.replace('### ', '')}</h3>\n"
        elif line.startswith('- '):
            if '<ul>' not in html:
                html += '<ul>\n'
            html += f"<li>{line.replace('- ', '')}</li>\n"
        elif line.startswith('| '):
            html += line.replace('|', '</td><td>').replace('<td>', '<td>', 1).replace('</td><td>', '</td><td>', 1) + '\n'
        elif line.strip() == '':
            html += '<p></p>\n'
        else:
            html += f"<p>{line}</p>\n"
    
    html += """
</body>
</html>
"""
    return html

if __name__ == "__main__":
    print("=" * 60)
    print("Converting PROJECT_REPORT.md to PDF...")
    print("=" * 60)
    
    success = markdown_to_pdf()
    
    if success:
        pdf_path = Path("PROJECT_REPORT.pdf")
        if pdf_path.exists():
            size_mb = pdf_path.stat().st_size / (1024 * 1024)
            print(f"File size: {size_mb:.2f} MB")
            print(f"Location: {pdf_path.absolute()}")
            print("\n✅ PDF conversion complete!")
        else:
            html_path = Path("PROJECT_REPORT.html")
            if html_path.exists():
                print(f"HTML file created at: {html_path.absolute()}")
                print("Please use an online converter or PDF tool to convert HTML to PDF")
    else:
        print("❌ Conversion failed")
