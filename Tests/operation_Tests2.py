from docx import Document

# Create a new document
doc = Document()

# --- Normal text ---
doc.add_paragraph("This is normal text.", style="Normal")

# --- Heading 1 ---
doc.add_paragraph("This is Heading 1", style="Heading1")

# --- Heading 2 ---
doc.add_paragraph("This is Heading 2", style="Heading2")

# --- Bold ---
para = doc.add_paragraph(style="Normal")
run = para.add_run("This is bold text")
run.bold = True

# --- Italic ---
para = doc.add_paragraph(style="Normal")
run = para.add_run("This is italic text")
run.italic = True

# --- Underlined ---
para = doc.add_paragraph(style="Normal")
run = para.add_run("This is underlined text")
run.underline = True

# --- Bullet list ---
doc.add_paragraph("First bullet point", style="ListBullet")
doc.add_paragraph("Second bullet point", style="ListBullet")

# --- Numbered list ---
doc.add_paragraph("First numbered item", style="ListNumber")
doc.add_paragraph("Second numbered item", style="ListNumber")

# Save the document
doc.save("styled_test.docx")
