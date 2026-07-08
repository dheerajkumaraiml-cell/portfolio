from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem

out = Path('resume.pdf')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleStyle', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=20, leading=24, textColor=colors.HexColor('#111827')))
styles.add(ParagraphStyle(name='SubStyle', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, leading=12, textColor=colors.HexColor('#4b5563')))
styles.add(ParagraphStyle(name='SectionStyle', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=12, leading=14, textColor=colors.HexColor('#1d4ed8')))
styles.add(ParagraphStyle(name='BodyStyle', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, leading=13, textColor=colors.HexColor('#111827')))
styles.add(ParagraphStyle(name='SmallStyle', parent=styles['BodyText'], fontName='Helvetica', fontSize=9, leading=11, textColor=colors.HexColor('#374151')))

story = []
story.append(Paragraph('DHEERAJ KUMAR', styles['TitleStyle']))
story.append(Paragraph('AI & ML Enthusiast · Python Developer · Data Science Learner', styles['SubStyle']))
story.append(Spacer(1, 8))
story.append(Paragraph('Motivated MCA student focused on artificial intelligence, machine learning, NLP, and building practical data-driven solutions with clean Python workflows.', styles['BodyStyle']))
story.append(Spacer(1, 10))

story.append(Paragraph('Education', styles['SectionStyle']))
story.append(Paragraph('MCA (AI & ML) — Chandigarh University', styles['BodyStyle']))
story.append(Paragraph('Developing expertise in machine learning systems, deep learning fundamentals, and applied AI projects.', styles['SmallStyle']))
story.append(Spacer(1, 10))

story.append(Paragraph('Core Skills', styles['SectionStyle']))
story.append(Paragraph('Python · Machine Learning · Deep Learning · NLP · SQL · Flask · AWS SageMaker · Data Analysis', styles['BodyStyle']))
story.append(Spacer(1, 10))

story.append(Paragraph('Selected Projects', styles['SectionStyle']))
items = [
    'Built AI/ML projects involving end-to-end pipelines, model evaluation, and deployment-ready workflows.',
    'Developed data analysis solutions using Python, visualization, and structured datasets.',
    'Explored NLP and intelligent automation use cases with modern model-driven approaches.'
]
story.append(ListFlowable([ListItem(Paragraph(item, styles['BodyStyle'])) for item in items], bulletType='bullet', start='•'))
story.append(Spacer(1, 10))

story.append(Paragraph('Certifications', styles['SectionStyle']))
story.append(Paragraph('AI/ML-related certifications and hands-on training experience.', styles['BodyStyle']))
story.append(Paragraph('Continuous learning in cloud, analytics, and modern AI tools.', styles['BodyStyle']))
story.append(Spacer(1, 10))

story.append(Paragraph('Contact', styles['SectionStyle']))
story.append(Paragraph('Email: dheeraj.aiml@gmail.com', styles['BodyStyle']))
story.append(Paragraph('GitHub: github.com/dheerajkumaraiml-cell', styles['BodyStyle']))

pdf = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
pdf.build(story)
print(f'Created {out.resolve()}')
