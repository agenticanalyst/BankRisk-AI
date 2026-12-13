import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView

app = QApplication(sys.argv)
view = QWebEngineView()

def handle_pdf(path):
    print("PDF saved successfully to:", path)
    app.quit()

def handle_load(ok):
    print("Loaded HTML ok:", ok)
    view.page().printToPdf("test_webengine.pdf")

view.loadFinished.connect(handle_load)
view.page().pdfPrintingFinished.connect(handle_pdf)
view.setHtml("<html><body style='font-family:Times New Roman;'><h1 style='color:#002060;'>Test Academic Header</h1><p>Testing printToPdf in PyQt5.</p></body></html>")

app.exec_()
