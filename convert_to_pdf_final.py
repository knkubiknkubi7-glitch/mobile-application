#!/usr/bin/env python3
"""
Convert Markdown to PDF using reportlab - Fixed Version
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak, Spacer
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from pathlib import Path
import re

def clean_text_for_paragraph(text):
    """Clean text to avoid HTML parsing issues"""
    # Remove special markdown characters
    text = text.replace('**', '')
    text = text.replace('*', '')
    text = text.replace('__', '')
    text = text.replace('_', '')
    text = text.replace('`', '')
    text = text.replace(':', ': ')
    
    # Escape problematic characters
    text = text.replace('&', 'and')
    text = text.replace('<', ' ')
    text = text.replace('>', ' ')
    text = text.replace('{', '')
    text = text.replace('}', '')
    text = text.replace('|', ' ')
    
    return text.strip()

def markdown_to_pdf(md_file, pdf_file):
    """Convert markdown to PDF using reportlab"""
    
    # Read markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF
    doc = SimpleDocTemplate(
        pdf_file, 
        pagesize=A4,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a73e8'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#1a73e8'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=colors.HexColor('#4285f4'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=colors.HexColor('#4285f4'),
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_JUSTIFY,
        spaceAfter=8,
        leading=14
    )
    
    # Process content line by line
    lines = content.split('\n')
    
    for line in lines:
        if not line.strip():
            elements.append(Spacer(1, 0.1*inch))
            continue
        
        # Page breaks
        if line.strip() == '---':
            elements.append(PageBreak())
            continue
        
        # Titles
        if line.startswith('# '):
            text = clean_text_for_paragraph(line.replace('# ', ''))
            elements.append(Paragraph(text, title_style))
            elements.append(Spacer(1, 0.2*inch))
        
        # Headings level 1
        elif line.startswith('## '):
            text = clean_text_for_paragraph(line.replace('## ', ''))
            elements.append(Paragraph(text, heading1_style))
            elements.append(Spacer(1, 0.15*inch))
        
        # Headings level 2
        elif line.startswith('### '):
            text = clean_text_for_paragraph(line.replace('### ', ''))
            elements.append(Paragraph(text, heading2_style))
            elements.append(Spacer(1, 0.1*inch))
        
        # Headings level 3
        elif line.startswith('#### '):
            text = clean_text_for_paragraph(line.replace('#### ', ''))
            elements.append(Paragraph(text, heading3_style))
            elements.append(Spacer(1, 0.08*inch))
        
        # Lists
        elif line.strip().startswith('- '):
            text = clean_text_for_paragraph(line.replace('- ', ''))
            elements.append(Paragraph(f"• {text}", normal_style))
        
        # Tables and other lines (simplified)
        elif line.strip().startswith('| '):
            text = line.replace('|', ' ').strip()
            text = clean_text_for_paragraph(text)
            if text:
                elements.append(Paragraph(text, normal_style))
        
        # Regular text
        elif line.strip():
            text = clean_text_for_paragraph(line)
            if text:
                elements.append(Paragraph(text, normal_style))
    
    # Build PDF
    try:
        doc.build(elements)
        return True
    except Exception as e:
        print(f"Error building PDF: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    md_file = "PROJECT_REPORT.md"
    pdf_file = "PROJECT_REPORT.pdf"
    
    print("=" * 70)
    print("Converting PROJECT_REPORT.md to PDF")
    print("=" * 70)
    print()
    
    if not Path(md_file).exists():
        print(f"Error: {md_file} not found")
        exit(1)
    
    print(f"Input:  {md_file}")
    print(f"Output: {pdf_file}")
    print()
    
    try:
        print("Processing... ", end="", flush=True)
        success = markdown_to_pdf(md_file, pdf_file)
        
        if success and Path(pdf_file).exists():
            size_bytes = Path(pdf_file).stat().st_size
            size_mb = size_bytes / (1024 * 1024)
            
            print("DONE!")
            print()
            print("=" * 70)
            print("SUCCESS: PDF created successfully!")
            print("=" * 70)
            print()
            print(f"File Size: {size_mb:.2f} MB ({size_bytes:,} bytes)")
            print()
            print("DOWNLOAD LINK:")
            print("-" * 70)
            full_path = Path(pdf_file).absolute()
            print(f"{full_path}")
            print("-" * 70)
            print()
            
        else:
            print("FAILED")
            print(f"Error: PDF not created")
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
