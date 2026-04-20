#!/usr/bin/env python3
"""
Convert Markdown to PDF using reportlab
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import re
from pathlib import Path

def markdown_to_pdf(md_file, pdf_file):
    """Convert markdown to PDF"""
    
    # Read markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF
    doc = SimpleDocTemplate(pdf_file, pagesize=A4,
                           rightMargin=0.75*inch,
                           leftMargin=0.75*inch,
                           topMargin=0.75*inch,
                           bottomMargin=0.75*inch)
    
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
        fontName='Helvetica-Bold',
        borderPadding=10,
        borderColor=colors.HexColor('#1a73e8'),
        borderWidth=0,
        borderBottomWidth=2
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
        spaceAfter=8
    )
    
    code_style = ParagraphStyle(
        'Code',
        parent=styles['Normal'],
        fontSize=8,
        fontName='Courier',
        backgroundColor=colors.HexColor('#f4f4f4'),
        leftIndent=10,
        rightIndent=10,
        spaceAfter=8
    )
    
    # Process content
    lines = content.split('\n')
    in_code_block = False
    code_lines = []
    in_table = False
    
    for line in lines:
        # Skip empty lines between sections
        if not line.strip():
            if code_lines:
                # Flush code block
                code_text = '\n'.join(code_lines)
                elements.append(Paragraph(f"<font face='Courier'><font size='8'>{code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')}</font></font>", code_style))
                elements.append(Spacer(1, 0.2*inch))
                code_lines = []
                in_code_block = False
            else:
                elements.append(Spacer(1, 0.1*inch))
            continue
        
        # Code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                code_text = '\n'.join(code_lines)
                elements.append(Paragraph(f"<font face='Courier'><font size='8'>{code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')}</font></font>", code_style))
                elements.append(Spacer(1, 0.2*inch))
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            continue
        
        if in_code_block:
            code_lines.append(line)
            continue
        
        # Titles/Headings
        if line.startswith('# '):
            text = line.replace('# ', '').strip()
            elements.append(Paragraph(text, title_style))
            elements.append(Spacer(1, 0.2*inch))
        
        elif line.startswith('## '):
            text = line.replace('## ', '').strip()
            elements.append(Paragraph(text, heading1_style))
            elements.append(Spacer(1, 0.15*inch))
        
        elif line.startswith('### '):
            text = line.replace('### ', '').strip()
            elements.append(Paragraph(text, heading2_style))
            elements.append(Spacer(1, 0.1*inch))
        
        elif line.startswith('#### '):
            text = line.replace('#### ', '').strip()
            elements.append(Paragraph(text, heading3_style))
            elements.append(Spacer(1, 0.08*inch))
        
        # Lists
        elif line.strip().startswith('- '):
            text = line.replace('- ', '').strip()
            elements.append(Paragraph(f"• {text}", normal_style))
        
        # Tables (simple handling)
        elif line.strip().startswith('| '):
            elements.append(Paragraph(line.strip(), normal_style))
        
        # Regular text
        elif line.strip():
            # Clean up markdown formatting
            text = line.strip()
            text = text.replace('[', '').replace(']', '')  # Remove brackets from links
            text = text.replace('**', '<b>').replace('**', '</b>')  # Bold
            text = text.replace('*', '<i>').replace('*', '</i>')  # Italic
            text = text.replace('`', '<font face="Courier"><font size="9">')  # Code inline
            
            elements.append(Paragraph(text, normal_style))
        
        # Page break on section markers
        if line.startswith('---'):
            elements.append(PageBreak())
    
    # Build PDF
    try:
        doc.build(elements)
        return True
    except Exception as e:
        print(f"Error building PDF: {e}")
        return False

if __name__ == "__main__":
    md_file = "PROJECT_REPORT.md"
    pdf_file = "PROJECT_REPORT.pdf"
    
    print("=" * 70)
    print("Converting PROJECT_REPORT.md to PDF...")
    print("=" * 70)
    print()
    
    if not Path(md_file).exists():
        print(f"❌ Error: {md_file} not found")
        exit(1)
    
    print(f"📄 Input file: {md_file}")
    print(f"📕 Output file: {pdf_file}")
    print()
    
    try:
        success = markdown_to_pdf(md_file, pdf_file)
        
        if success and Path(pdf_file).exists():
            size_bytes = Path(pdf_file).stat().st_size
            size_mb = size_bytes / (1024 * 1024)
            
            print("✅ SUCCESS: PDF conversion complete!")
            print()
            print(f"📊 File Information:")
            print(f"   File size: {size_mb:.2f} MB ({size_bytes:,} bytes)")
            print(f"   Location: {Path(pdf_file).absolute()}")
            print()
            print("📥 Download Link:")
            print(f"   {Path(pdf_file).absolute()}")
            print()
            print("=" * 70)
        else:
            print("❌ Error: PDF generation failed")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
