"""Print the text of a .docx file, one paragraph per line (no dependencies)."""
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

if len(sys.argv) != 2:
    sys.exit("usage: docx_to_md.py FILE.docx")
try:
    with zipfile.ZipFile(sys.argv[1]) as doc:
        root = ET.fromstring(doc.read("word/document.xml"))
except (OSError, KeyError, zipfile.BadZipFile) as error:
    sys.exit(f"Cannot read {sys.argv[1]}: {error}")
sys.stdout.reconfigure(encoding="utf-8")
for paragraph in root.iter(W + "p"):
    text = "".join(node.text or "" for node in paragraph.iter(W + "t"))
    if text.strip():
        print(text)
