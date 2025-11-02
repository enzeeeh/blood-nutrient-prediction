# PT Forger Enhanced PowerPoint Presentation with Detailed Explanations
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_enhanced_presentation():
    """
    Create PowerPoint presentation with detailed explanations and narrative
    """
    
    # Create presentation
    prs = Presentation()
    
    # Define colors
    primary_color = RGBColor(0, 102, 204)  # Professional Blue
    success_color = RGBColor(51, 153, 102)   # Success Green
    reject_color = RGBColor(204, 0, 0)       # Rejection Red
    warning_color = RGBColor(255, 102, 0)    # Warning Orange
    
    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Blood Nutrient Prediction Model"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    subtitle.text = """PT Forger Technology Company
Advanced AI Development & Statistical Analysis
Complete Methodology & Learning Journey

Data Science Team • November 2025
Evidence-Based Machine Learning Solutions"""
    
    # Slide 2: Understanding the Problem
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Understanding the Machine Learning Problem"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """🎯 What We're Solving: Regression Problem
We're predicting continuous blood nutrient levels (target variable) from 8 biomarker 
measurements (v1-v8). This is regression, not classification - we predict numerical 
values, not categories.

Real-World Application:
Doctors can input patient biomarker readings and instantly get predicted nutrient 
levels, enabling faster diagnosis without specialized testing.

🔬 Four Critical Research Questions:
1. Laboratory Consistency: Do both labs produce similar results?
2. Data Approval: Can we safely combine lab data for modeling?
3. Model Development: Build reliable prediction system
4. Production Strategy: Deploy in real clinical environment

📊 Our Dataset Challenge:
160 blood samples from two laboratories (Lab 1: 100 samples, Lab 2: 60 samples). 
The key question: Are these laboratories measuring the same way, or do they have 
systematic differences that would make combining their data scientifically invalid?"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 3: Critical Discovery
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🚨 SHOCKING DISCOVERY: Laboratories Are Fundamentally Different!"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = reject_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Our comprehensive statistical analysis revealed a critical data quality issue that 
would have led to unreliable models if not caught early.

Statistical Evidence of Systematic Bias:
We conducted rigorous tests (t-tests, Kolmogorov-Smirnov, Levene's tests) and found:
• 88.9% of features show significantly different means between labs
• 100% of features have different measurement precision
• Large effect sizes indicate substantial systematic bias

Critical Examples:
Lab 2 consistently measures 20-100% higher than Lab 1 across most biomarkers. 
For example, biomarker v1 shows Lab 2 values double those of Lab 1 (573.9 vs 279.5).

Business Impact:
This isn't random measurement error - it's systematic bias suggesting different 
calibration standards, procedures, or equipment. Combining this data would create 
an unreliable model that performs unpredictably.

EVIDENCE-BASED DECISION: REJECT combination (11.1% consistency vs 80% required)"""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 4: Why We Tried Combined Approach First
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Why We Tried Combined Modeling First"
    title_frame.paragraphs[0].font.size = Pt(30)
    title_frame.paragraphs[0].font.color.rgb = warning_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """🤔 Business Logic: Why Show the "Failed" Approach?

Natural Business Expectation:
"We have data from two labs - can't we use ALL our data together?" This is every 
stakeholder's first instinct: maximize data usage for better models.

Our Strategic Approach:
1. Demonstrate Due Diligence: Prove we tried the "obvious" approach thoroughly
2. Evidence-Based Rejection: Show systematic failure to justify lab-specific solution
3. Educational Value: Complete analytical journey builds stakeholder confidence
4. Prevent Future Mistakes: Document why obvious approach fails

Progressive Improvement Attempts (Combined Data):
• Baseline: R² = 0.347 (Gradient Boosting)
• Hyperparameter Optimization: R² = 0.285 (-18% WORSE!)
• Feature Engineering: R² = 0.271 (-22% WORSE!)
• Polynomial Features: R² = 0.207 (-40% WORSE!)
• Ensemble Methods: R² = 0.303 (-13% WORSE!)

KEY INSIGHT: ALL improvements made performance worse - systematic evidence 
that combining laboratories is fundamentally wrong."""
    content_frame.paragraphs[0].font.size = Pt(14)
    
    # Slide 5: Corrected Approach Success
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "✅ Corrected Approach: Lab-Specific Modeling SUCCESS"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Lab-Specific Cross-Validation Methodology:

Why This Works:
Each laboratory has consistent measurement characteristics. By developing separate 
models, we respect each lab's unique calibration and avoid cross-contamination 
between different measurement systems.

Performance Results:
• Combined Dataset: R² = 0.347 (unreliable, inconsistent)
• Lab 1 Specific: R² = 0.52 (+50% improvement!)
• Lab 2 Specific: R² = 0.32 (clean model, needs more data)

Cross-Validation Approach:
- Lab 1: 5-fold CV within 100 Lab 1 samples only
- Lab 2: 5-fold CV within 60 Lab 2 samples only
- Result: No cross-contamination, reliable performance estimates

Business Value:
This validates our rejection of the combined approach and provides a clear path 
forward with laboratory-aware deployment strategy."""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 6: Key ML Insights
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🧠 Critical Machine Learning Lessons Learned"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Three Fundamental Insights for AI Development:

1. Data Quality > Model Complexity
Clean, consistent data from a single source always outperforms sophisticated 
algorithms applied to mixed, inconsistent data. Our Lab 1 simple model (R² = 0.52) 
beat any complex model trained on combined data.

2. Statistical Validation Must Precede Modeling
Before any machine learning work begins, validate that your data sources are 
compatible. The time invested in statistical testing saved months of modeling 
work on an inappropriate dataset.

3. Progressive Improvement Can Systematically Fail
When ALL advanced techniques make performance worse, this indicates fundamental 
data incompatibility, not algorithmic limitations. This pattern is diagnostic of 
systematic bias in the underlying data.

Practical Application:
These principles apply beyond laboratory data to any multi-source machine learning 
project: different hospitals, sensors, time periods, or geographic regions."""
    content_frame.paragraphs[0].font.size = Pt(14)
    
    # Slide 7: Business Impact
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "💼 Business Impact & Strategic Value"
    title_frame.paragraphs[0].font.size = Pt(30)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Value Delivered to PT Forger:

Risk Prevention:
Avoided deployment of a model with 70% unexplained variance that would have 
failed in production, potentially damaging PT Forger's reputation and client trust.

Quality Insights:
Identified critical laboratory standardization needs, providing actionable 
recommendations for operational improvements that extend beyond this single project.

Methodology Validation:
Established a rigorous, evidence-based framework for multi-laboratory data analysis 
that can be applied to future projects, creating reusable intellectual property.

Scientific Credibility:
Demonstrated PT Forger's commitment to scientific rigor over deployment speed, 
positioning the company as a trustworthy AI partner in healthcare applications.

Strategic Foundation:
Created clear roadmap for laboratory harmonization and scalable deployment 
architecture that serves PT Forger's long-term business objectives."""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 8: Implementation Roadmap
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🚀 Strategic Implementation Roadmap"
    title_frame.paragraphs[0].font.size = Pt(30)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Three-Phase Implementation Strategy:

IMMEDIATE ACTIONS (2-4 weeks):
Deploy separate Lab 1 and Lab 2 prediction models in production with clear 
laboratory identification systems. Investigate root causes of measurement 
differences through calibration audits and procedure reviews.

SHORT-TERM STRATEGY (1-3 months):
Implement laboratory standardization efforts including unified protocols, 
cross-training of personnel, and inter-laboratory quality assurance programs. 
Collect additional data for Lab 2 (target: 200+ samples) to improve model performance.

LONG-TERM VISION (6-12 months):
Achieve complete laboratory harmonization through standardized procedures and 
equipment. Collect new harmonized dataset with unified measurement protocols. 
Develop single unified model post-standardization while maintaining the 
laboratory-aware deployment architecture as a fallback.

Success Metrics:
Lab 1 model approaching production readiness (R² ≈ 0.5+), clear path for Lab 2 
improvement, established quality control framework that prevents future data 
quality issues across PT Forger's portfolio."""
    content_frame.paragraphs[0].font.size = Pt(13)
    
    # Save presentation
    prs.save('PT_Forger_Enhanced_Blood_Nutrient_Analysis.pptx')
    print("✅ Enhanced PowerPoint presentation created successfully!")
    print("📂 Location: PT_Forger_Enhanced_Blood_Nutrient_Analysis.pptx")
    print("📊 8 slides with detailed explanations and narrative content")
    
    return prs

if __name__ == "__main__":
    create_enhanced_presentation()