from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def make_pdf(result):
    styles, buffer = getSampleStyleSheet(), BytesIO()
    story = [Paragraph("ORACLE intelligence brief", styles["Title"]),
             Paragraph(escape(result["question"]), styles["Italic"]), Spacer(1, 12)]
    for line in result["report"].splitlines():
        text = escape(line.lstrip("#").replace("**", "").strip())
        if text:
            story.append(Paragraph(text, styles["Heading2" if line.startswith("#") else "BodyText"]))
    story.append(Paragraph("Sources", styles["Heading2"]))
    for s in result["sources"]:
        story.append(Paragraph(escape(f"[{s['id']}] {s['title']} - {s['url']}"), styles["BodyText"]))
    SimpleDocTemplate(buffer).build(story)
    return buffer.getvalue()
