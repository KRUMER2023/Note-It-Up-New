from docx import Document
from docx.shared import Pt, RGBColor

doc = Document()

# Heading
doc.add_paragraph("Chapter 1: Introduction", style="Heading 1")

# Normal paragraph
p = doc.add_paragraph("This is some normal text. ")

# Append styled run to same paragraph
run = p.add_run("This part is bold and blue.")
run.bold = True
run.font.size = Pt(12)
# run.font.color.rgb = RGBColor(0, 0, 255)  # blue

# Bullet list
doc.add_paragraph("First bullet", style="List Bullet")
doc.add_paragraph("Second bullet", style="List Bullet")


# Save
doc.save("demo.docx")
