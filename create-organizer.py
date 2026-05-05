#!/usr/bin/env python3
"""
Create Module Organizer for "From Page to Voice: Dramatic Essay Delivery"
Uses python-docx library to generate a student-facing organizer workbook.
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_shading(paragraph, color):
    """Add background shading to a paragraph."""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    paragraph._element.get_or_add_pPr().append(shading_elm)

def create_organizer():
    """Create the module organizer document."""
    doc = Document()

    # Set margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Title
    title = doc.add_paragraph()
    title_run = title.add_run("From Page to Voice")
    title_run.font.size = Pt(24)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(44, 62, 80)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Subtitle
    subtitle = doc.add_paragraph()
    subtitle_run = subtitle.add_run("Dramatic Essay Delivery Capstone — Module Organizer")
    subtitle_run.font.size = Pt(14)
    subtitle_run.font.italic = True
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()  # Spacing

    # Central Question
    q_heading = doc.add_paragraph()
    q_heading_run = q_heading.add_run("Central Question:")
    q_heading_run.font.bold = True
    q_heading_run.font.size = Pt(12)
    add_shading(q_heading, "E8F4F8")

    q_text = doc.add_paragraph("How do you deliver your thinking so that others not only understand it, but feel its force?")
    q_text.paragraph_format.left_indent = Inches(0.25)

    doc.add_paragraph()

    # ===== WEEK 1 SECTION =====
    week1_heading = doc.add_paragraph()
    week1_run = week1_heading.add_run("WEEK 1: Preparing Your Delivery")
    week1_run.font.bold = True
    week1_run.font.size = Pt(14)
    week1_run.font.color.rgb = RGBColor(52, 152, 219)
    add_shading(week1_heading, "ECF0F1")

    # Essay Selection
    doc.add_paragraph("Essay I'm Revising:", style='Heading 3')
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("Essay Title: ").bold = True
    p.add_run("_" * 50 + "\n")
    p.add_run("Module it came from: ").bold = True
    p.add_run("_" * 40)

    doc.add_paragraph()

    # Reading Aloud Reflection
    doc.add_paragraph("Key Insights from Reading Aloud (Week 1.2):", style='Heading 3')
    p = doc.add_paragraph("When I read my essay aloud, I noticed:")
    p.paragraph_format.left_indent = Inches(0.25)
    for _ in range(3):
        doc.add_paragraph("", style='List Bullet')

    doc.add_paragraph()

    # Annotations and Marks
    doc.add_paragraph("My Annotations (Week 1.4):", style='Heading 3')
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("Marks I used: ").bold = True
    p.add_run("//SLOW  |  **PUNCH**  |  ---AWKWARD---  |  ((BREATH))\n")
    p.add_run("Places I marked for emphasis: \n")
    for _ in range(2):
        doc.add_paragraph("", style='List Bullet')

    doc.add_paragraph()

    # Vocabulary
    doc.add_paragraph("Vocabulary from This Week:", style='Heading 3')
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light Grid Accent 1'
    table.cell(0, 0).text = "Term"
    table.cell(0, 1).text = "My Definition"
    for i in range(1, 4):
        table.cell(i, 0).text = ""
        table.cell(i, 1).text = ""

    doc.add_paragraph()

    # Peer Feedback
    doc.add_paragraph("Peer Listening Feedback (Week 1.5):", style='Heading 3')
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("One thing I heard from a peer that helped: ").bold = True

    doc.add_paragraph()
    doc.add_paragraph()

    # ===== WEEK 2 SECTION =====
    week2_heading = doc.add_paragraph()
    week2_run = week2_heading.add_run("WEEK 2: Recording Your Delivery")
    week2_run.font.bold = True
    week2_run.font.size = Pt(14)
    week2_run.font.color.rgb = RGBColor(46, 204, 113)
    add_shading(week2_heading, "E8F8E8")

    # My Outline
    doc.add_paragraph("My Outline/Notes (Week 2.2):", style='Heading 3')
    p = doc.add_paragraph("(Paste your outline here or sketch your main points)")
    p.paragraph_format.left_indent = Inches(0.25)
    for _ in range(5):
        doc.add_paragraph("")

    # Confidence & Presence Notes
    doc.add_paragraph("Confidence & Presence (Week 2.1):", style='Heading 3')
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("My plan for delivery: ").bold = True
    p.add_run("\n")
    doc.add_paragraph("", style='List Bullet')
    doc.add_paragraph("", style='List Bullet')
    doc.add_paragraph("", style='List Bullet')

    doc.add_paragraph()

    # Recording Reflection
    doc.add_paragraph("After Recording (Week 2.5):", style='Heading 3')
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("How I felt about my recording: ").bold = True
    p.add_run("\n")

    doc.add_paragraph()
    doc.add_paragraph()

    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.add_run("What I'd do differently next time: ").bold = True
    p.add_run("\n")

    doc.add_paragraph()
    doc.add_paragraph()

    # ===== FINAL REFLECTION =====
    doc.add_page_break()

    final_heading = doc.add_paragraph()
    final_run = final_heading.add_run("Final Reflection Prompts")
    final_run.font.bold = True
    final_run.font.size = Pt(14)
    final_run.font.color.rgb = RGBColor(149, 165, 166)
    add_shading(final_heading, "ECF0F1")

    doc.add_paragraph("Answer these questions as you prepare your final submission:")

    prompts = [
        ("1. What surprised you?", "When you first heard yourself deliver your essay, what did you notice that you didn't expect?"),
        ("2. What was hardest?", "What was the biggest challenge in this module — pacing, emphasis, confidence, or something else?"),
        ("3. What did you learn about your argument?", "Did hearing yourself speak it change how you feel about what you wrote?"),
        ("4. What would you do differently?", "If you did this module again, what would you change?"),
        ("5. How will this transfer?", "Where else might this skill matter? (presentations, interviews, standing up for something)"),
    ]

    for prompt_title, prompt_desc in prompts:
        p = doc.add_paragraph()
        p_run = p.add_run(prompt_title)
        p_run.bold = True
        p_run.font.size = Pt(11)
        p.add_run(f"\n{prompt_desc}")

        for _ in range(3):
            doc.add_paragraph("")

    # ===== GLOSSARY =====
    doc.add_page_break()

    glossary_heading = doc.add_paragraph()
    glossary_run = glossary_heading.add_run("Glossary of Terms")
    glossary_run.font.bold = True
    glossary_run.font.size = Pt(14)
    glossary_run.font.color.rgb = RGBColor(149, 165, 166)
    add_shading(glossary_heading, "ECF0F1")

    glossary_terms = [
        ("Delivery", "How you present your argument — your voice, pace, emphasis, and presence."),
        ("Emphasis", "Giving special weight to certain words or phrases by slowing down, speaking louder, or pausing before them."),
        ("Pause", "A moment of silence. Pauses give your listener time to absorb what you've said and show you're thinking."),
        ("Presence", "The quality of being fully committed to what you're saying. It comes from clarity, confidence, and belief in your argument."),
        ("Annotation", "Marks you make on your essay (//SLOW, **PUNCH**, ((BREATH))) to guide your delivery."),
        ("Pacing", "The speed at which you speak. Good pacing varies — fast for excitement, slow for emphasis."),
        ("Note cards", "Prompts (not a script) that remind you what comes next. You speak from these, not read from them."),
        ("Oral delivery", "Speaking your argument aloud, as opposed to writing it or having someone read it."),
    ]

    for term, definition in glossary_terms:
        p = doc.add_paragraph()
        p_run = p.add_run(term + ": ")
        p_run.bold = True
        p.add_run(definition)

    # Save
    output_path = r"C:\Users\JessicaDrexel\OneDrive - OptimaEd\ELA\Capstone - From Page to Voice\module-organizer.docx"
    doc.save(output_path)
    print(f"Module organizer created: {output_path}")

if __name__ == "__main__":
    create_organizer()
