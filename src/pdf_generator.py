"""
PDF Report Generator Module
Generates comprehensive PDF reports for test cases and results
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
from typing import List, Dict
import os


class PDFReportGenerator:
    def __init__(self, output_dir: str = "reports"):
        """
        Initialize PDF report generator

        Args:
            output_dir: Directory to save PDF reports
        """
        self.output_dir = output_dir
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()

        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def _create_custom_styles(self):
        """Create custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a237e'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        # Subtitle style
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#303f9f'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))

        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading3'],
            fontSize=14,
            textColor=colors.HexColor('#3f51b5'),
            spaceAfter=10,
            spaceBefore=10,
            fontName='Helvetica-Bold'
        ))

    def generate_test_case_report(self, test_cases: List[Dict], url: str, ai_summary: str = "") -> str:
        """
        Generate PDF report for generated test cases

        Args:
            test_cases: List of test case dictionaries
            url: Website URL
            ai_summary: AI-generated summary text

        Returns:
            Path to generated PDF file
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"test_cases_{timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)

        doc = SimpleDocTemplate(filepath, pagesize=letter)
        story = []

        # Title
        title = Paragraph("AI-Generated Test Cases Report", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 0.2 * inch))

        # Report info
        info_data = [
            ['Website URL:', url],
            ['Report Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            ['Total Test Cases:', str(len(test_cases))],
        ]

        info_table = Table(info_data, colWidths=[2 * inch, 4.5 * inch])
        info_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#1a237e')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))

        story.append(info_table)
        story.append(Spacer(1, 0.3 * inch))

        # AI Summary (if provided)
        if ai_summary:
            story.append(Paragraph("AI Summary", self.styles['CustomSubtitle']))
            summary_text = Paragraph(ai_summary, self.styles['Normal'])
            story.append(summary_text)
            story.append(Spacer(1, 0.2 * inch))

        # Test cases section
        story.append(Paragraph("Generated Test Cases", self.styles['CustomSubtitle']))
        story.append(Spacer(1, 0.1 * inch))

        for idx, test_case in enumerate(test_cases, 1):
            # Test case header
            test_header = f"Test Case #{idx}: {test_case.get('test_name', 'Unnamed Test')}"
            story.append(Paragraph(test_header, self.styles['SectionHeader']))

            # Test case details
            tc_data = [
                ['Test ID:', test_case.get('test_id', 'N/A')],
                ['Test Type:', test_case.get('test_type', 'N/A')],
                ['Priority:', test_case.get('priority', 'N/A').upper()],
                ['Description:', test_case.get('description', 'No description')],
            ]

            tc_table = Table(tc_data, colWidths=[1.5 * inch, 5 * inch])
            tc_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#303f9f')),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f5f5f5')),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ]))

            story.append(tc_table)
            story.append(Spacer(1, 0.1 * inch))

            # Test steps
            steps = test_case.get('steps', [])
            if steps:
                story.append(Paragraph("<b>Test Steps:</b>", self.styles['Normal']))
                for step_idx, step in enumerate(steps, 1):
                    step_text = f"{step_idx}. {step}"
                    story.append(Paragraph(step_text, self.styles['Normal']))
                story.append(Spacer(1, 0.05 * inch))

            # Expected result
            expected = test_case.get('expected_result', 'N/A')
            story.append(Paragraph(f"<b>Expected Result:</b> {expected}", self.styles['Normal']))
            story.append(Spacer(1, 0.2 * inch))

        # Build PDF
        doc.build(story)
        return filepath

    def generate_test_results_report(self, test_results: List[Dict], summary: Dict, url: str, ai_summary: str = "") -> str:
        """
        Generate PDF report for test execution results

        Args:
            test_results: List of test result dictionaries
            summary: Test summary statistics
            url: Website URL
            ai_summary: AI-generated summary

        Returns:
            Path to generated PDF file
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"test_results_{timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)

        doc = SimpleDocTemplate(filepath, pagesize=letter)
        story = []

        # Title
        title = Paragraph("Test Execution Results Report", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 0.2 * inch))

        # Report info
        info_data = [
            ['Website URL:', url],
            ['Report Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            ['Total Tests:', str(summary.get('total_tests', 0))],
            ['Tests Passed:', str(summary.get('passed', 0))],
            ['Tests Failed:', str(summary.get('failed', 0))],
            ['Success Rate:', f"{summary.get('success_rate', 0)}%"],
            ['Total Execution Time:', f"{summary.get('total_execution_time', 0)} seconds"],
        ]

        info_table = Table(info_data, colWidths=[2 * inch, 4.5 * inch])
        info_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#1a237e')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))

        story.append(info_table)
        story.append(Spacer(1, 0.3 * inch))

        # AI Summary
        if ai_summary:
            story.append(Paragraph("Executive Summary", self.styles['CustomSubtitle']))
            summary_text = Paragraph(ai_summary, self.styles['Normal'])
            story.append(summary_text)
            story.append(Spacer(1, 0.3 * inch))

        # Test results summary table
        story.append(Paragraph("Test Results Summary", self.styles['CustomSubtitle']))
        story.append(Spacer(1, 0.1 * inch))

        # Create results table
        table_data = [['#', 'Test ID', 'Test Name', 'Type', 'Status', 'Time (s)', 'Error']]

        for idx, result in enumerate(test_results, 1):
            status = result.get('status', 'FAIL')
            status_color = colors.green if status == 'PASS' else colors.red

            table_data.append([
                str(idx),
                result.get('test_id', 'N/A'),
                result.get('test_name', 'Unknown')[:30],
                result.get('test_type', 'N/A')[:15],
                status,
                str(result.get('execution_time', 0)),
                result.get('error_message', 'None')[:30] if result.get('error_message') else 'None'
            ])

        results_table = Table(table_data, colWidths=[0.4*inch, 0.8*inch, 2*inch, 1*inch, 0.8*inch, 0.7*inch, 1.8*inch])

        # Style for results table
        table_style = [
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3f51b5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')]),
        ]

        # Color code status column
        for idx, result in enumerate(test_results, 1):
            status = result.get('status', 'FAIL')
            if status == 'PASS':
                table_style.append(('TEXTCOLOR', (4, idx), (4, idx), colors.green))
                table_style.append(('FONTNAME', (4, idx), (4, idx), 'Helvetica-Bold'))
            else:
                table_style.append(('TEXTCOLOR', (4, idx), (4, idx), colors.red))
                table_style.append(('FONTNAME', (4, idx), (4, idx), 'Helvetica-Bold'))

        results_table.setStyle(TableStyle(table_style))
        story.append(results_table)
        story.append(Spacer(1, 0.3 * inch))

        # Detailed results section
        story.append(PageBreak())
        story.append(Paragraph("Detailed Test Results", self.styles['CustomSubtitle']))
        story.append(Spacer(1, 0.2 * inch))

        for idx, result in enumerate(test_results, 1):
            status = result.get('status', 'FAIL')
            status_color = '#4caf50' if status == 'PASS' else '#f44336'

            test_header = f"<font color='{status_color}'><b>{status}</b></font> - Test #{idx}: {result.get('test_name', 'Unknown')}"
            story.append(Paragraph(test_header, self.styles['SectionHeader']))

            detail_data = [
                ['Test ID:', result.get('test_id', 'N/A')],
                ['Test Type:', result.get('test_type', 'N/A')],
                ['Status:', result.get('status', 'FAIL')],
                ['Execution Time:', f"{result.get('execution_time', 0)} seconds"],
                ['Timestamp:', result.get('timestamp', 'N/A')],
            ]

            if result.get('error_message'):
                detail_data.append(['Error Message:', result.get('error_message', '')])

            detail_table = Table(detail_data, colWidths=[1.5 * inch, 5 * inch])
            detail_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#fafafa')),
            ]))

            story.append(detail_table)
            story.append(Spacer(1, 0.15 * inch))

        # Build PDF
        doc.build(story)
        return filepath
