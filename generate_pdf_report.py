import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def create_report():
    pdf_filename = "covid19_patient_analysis_report.pdf"
    
    # Page setup - 0.5 inch margins
    doc = SimpleDocTemplate(
        pdf_filename, 
        pagesize=letter,
        rightMargin=36, 
        leftMargin=36, 
        topMargin=36, 
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#0f172a'),
        alignment=1, # Center
        spaceAfter=10
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#475569'),
        alignment=1, # Center
        spaceAfter=20
    )
    
    h1_style = ParagraphStyle(
        'H1Style',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1e293b'),
        spaceBefore=10,
        spaceAfter=6
    )
    
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor('#334155'),
        spaceAfter=8
    )
    
    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Code'],
        fontName='Courier',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#0f172a'),
        backColor=colors.HexColor('#f8fafc'),
        borderColor=colors.HexColor('#e2e8f0'),
        borderWidth=0.5,
        borderPadding=6,
        spaceAfter=8
    )

    story = []
    
    # --- Title Section ---
    story.append(Paragraph("Minor Project: COVID-19 Patient Data Analysis", title_style))
    story.append(Paragraph("Exploratory Data Analysis, Preprocessing & Visualizations", subtitle_style))
    story.append(Spacer(1, 10))
    
    # --- Section 1: Dataset Exploration ---
    story.append(Paragraph("1. Dataset Exploration", h1_style))
    story.append(Paragraph("This project is a detailed Exploratory Data Analysis (EDA) on early COVID-19 patient records. Below is the basic structure, column profile, and missing value counts analysed from the dataset:", body_style))
    
    info_text = (
        "<b>Dataset Dimensions:</b> 10 Rows, 14 Columns<br/><br/>"
        "<b>Column List:</b><br/>"
        "id, sex, birth_year, country, region, group, infection_reason, "
        "infection_order, infected_by, contact_number, confirmed_date, "
        "released_date, deceased_date, state<br/><br/>"
        "<b>Missing Value Breakdown:</b><br/>"
        "id: 0 | sex: 0 | birth_year: 0 | country: 0 | region: 0 | group: 10<br/>"
        "infection_reason: 0 | infection_order: 0 | infected_by: 6 | contact_number: 6<br/>"
        "confirmed_date: 0 | released_date: 2 | deceased_date: 10 | state: 0"
    )
    story.append(Paragraph(info_text, code_style))
    story.append(Spacer(1, 5))
    
    # --- Section 2: Demographics ---
    story.append(Paragraph("2. Demographics Analysis", h1_style))
    story.append(Paragraph("Patient ages are computed dynamically from their birth year relative to 2020. The charts below display the gender and age distributions:", body_style))
    
    if os.path.exists("plots/gender_distribution.png"):
        story.append(Image("plots/gender_distribution.png", width=240, height=160))
        story.append(Spacer(1, 5))
        
    if os.path.exists("plots/age_distribution.png"):
        story.append(Image("plots/age_distribution.png", width=300, height=185))
    
    # --- Section 3: Geographical & Infection Analysis ---
    story.append(PageBreak())
    story.append(Paragraph("3. Geographical and Infection Analysis", h1_style))
    story.append(Paragraph("The analysis traces patient regions and the primary sources/reasons of exposure:", body_style))
    
    if os.path.exists("plots/top_10_regions.png"):
        story.append(Image("plots/top_10_regions.png", width=340, height=170))
        story.append(Spacer(1, 10))
        
    if os.path.exists("plots/infection_sources.png"):
        story.append(Image("plots/infection_sources.png", width=340, height=170))

    # --- Section 4: Patient Outcomes & Recovery ---
    story.append(PageBreak())
    story.append(Paragraph("4. Patient Outcomes and Recovery Timeline", h1_style))
    story.append(Paragraph("Recovery timeline calculates days elapsed between confirmation date and release date:", body_style))
    
    story.append(Paragraph("<b>Average Recovery Time:</b> 16.25 Days", code_style))
    
    if os.path.exists("plots/patient_outcomes.png"):
        story.append(Image("plots/patient_outcomes.png", width=240, height=160))
        story.append(Spacer(1, 10))
        
    if os.path.exists("plots/recovery_time_distribution.png"):
        story.append(Image("plots/recovery_time_distribution.png", width=300, height=185))

    # --- Section 5: Exposure & Correlation ---
    story.append(PageBreak())
    story.append(Paragraph("5. Exposure Risk and Correlation Analysis", h1_style))
    story.append(Paragraph("Distribution of contact exposure and correlation heatmap of numerical patient features (age, contact exposure, and recovery days):", body_style))
    
    if os.path.exists("plots/contact_exposure.png"):
        story.append(Image("plots/contact_exposure.png", width=300, height=150))
        story.append(Spacer(1, 10))
        
    if os.path.exists("plots/correlation_matrix.png"):
        story.append(Image("plots/correlation_matrix.png", width=280, height=200))

    # Build PDF
    doc.build(story)
    print("Report PDF generated successfully!")

if __name__ == "__main__":
    create_report()
