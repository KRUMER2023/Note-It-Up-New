from docx import Document

doc = Document()

text = "Hello NOTEITUP"

# 1. Normal (paste as it is)
doc.add_paragraph(text, style="Normal")

# 2. Heading 1
doc.add_paragraph(text, style="Heading 1")

# 3. Heading 2
doc.add_paragraph(text, style="Heading 2")

# 4. Bold
p = doc.add_paragraph()
run = p.add_run(text)
run.bold = True

# 5. Italic
p = doc.add_paragraph()
run = p.add_run(text)
run.italic = True

# 6. Bullet
doc.add_paragraph(text, style="List Bullet")

# 7. Underlined
p = doc.add_paragraph()
run = p.add_run(text)
run.underline = True

doc.save("example_styles.docx")
