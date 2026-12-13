import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QTextDocument
from PyQt5.QtPrintSupport import QPrinter

app = QApplication(sys.argv)
doc = QTextDocument()

html = """
<html>
<head>
<style>
    body { font-family: 'Times New Roman', serif; font-size: 12pt; color: #222; }
    h1 { color: #002060; font-size: 16pt; border-bottom: 2px solid #002060; padding-bottom: 4px; }
    h2 { color: #003366; font-size: 14pt; }
    table { width: 100%; border-collapse: collapse; margin-top: 10px; }
    th { background-color: #002060; color: white; padding: 6px; font-size: 10pt; }
    td { border: 1px solid #CBD5E1; padding: 6px; font-size: 10pt; }
    .alt { background-color: #F8FAFC; }
    .page-break { page-break-before: always; }
</style>
</head>
<body>
    <h1>AI-Powered Banking Credit Risk Intelligence & Decision Support System</h1>
    <p>This is a test of QTextDocument generating A4 PDF.</p>
    <table>
        <tr><th>ID</th><th>Requirement</th></tr>
        <tr class="alt"><td>FR-01</td><td>Authentication</td></tr>
        <tr><td>FR-02</td><td>Prediction</td></tr>
    </table>
</body>
</html>
"""

doc.setHtml(html)

printer = QPrinter(QPrinter.HighResolution)
printer.setOutputFormat(QPrinter.PdfFormat)
printer.setPageSize(QPrinter.A4)
printer.setOutputFileName("test_table.pdf")
doc.print_(printer)
print("test_table.pdf generated successfully!")
