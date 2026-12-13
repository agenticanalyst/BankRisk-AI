import docx
import os

doc_path = r"AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx"
doc = docx.Document(doc_path)

print("=== DOCX AUDIT REPORT ===")
print("Paragraph count:", len(doc.paragraphs))
print("Table count:", len(doc.tables))
print("Section count:", len(doc.sections))

# Check images
images = []
for p in doc.paragraphs:
    blips = p._element.xpath('.//a:blip/@r:embed')
    if blips:
        for rId in blips:
            target = doc.part.rels[rId].target_ref
            images.append(target)
print("Total embedded images found:", len(images))
print("Unique image targets:", set(images))

# Check headings
headings = [p.text.strip() for p in doc.paragraphs if p.text.strip().startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.', '11.', '12.', '13.', '14.', '15.', '16.', '17.', '18.', '19.', '20.', 'CERTIFICATE', 'DECLARATION', 'FORWARD', 'ACKNOWLEDGEMENTS', 'ABSTRACT', 'TABLE OF CONTENTS'))]
print(f"\nIdentified Major Headings (count={len(headings)}):")
for h in headings:
    print(f"  - {h}")

# Check key strings
full_text = " ".join([p.text for p in doc.paragraphs])
checks = [
    "0228AS241027", "0228AS241018", "Saurabh Sen", "Palak Rai",
    "Ms. Swati Thakur", "Prof. Nitin Shukla", "Dr. Avinash Gour",
    "Shri Ram Group of Institutions", "Rajiv Gandhi Proudyogiki Vishwavidyalaya",
    "2026–2027", "89.50%", "0.9739", "RandomForestClassifier", "PySpark"
]
print("\nKey String Verification:")
for c in checks:
    print(f"  - '{c}': {c in full_text}")
