# PT Forger Blood Nutrient Prediction Model - Enhanced PowerPoint Presentation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from io import BytesIO

def create_enhanced_model_presentation():
    """
    Create comprehensive PowerPoint presentation with detailed explanations
    """
    
    # Create presentation
    prs = Presentation()
    
    # Define enhanced color scheme
    primary_color = RGBColor(0, 102, 204)  # Professional Blue
    secondary_color = RGBColor(255, 102, 0)  # Alert Orange
    success_color = RGBColor(51, 153, 102)   # Success Green
    reject_color = RGBColor(204, 0, 0)       # Rejection Red
    warning_color = RGBColor(255, 193, 7)    # Warning Yellow
    
    # Slide 1: Enhanced Title Slide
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
    
    # Slide 2: Problem Understanding & Fundamentals
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Understanding the Machine Learning Problem"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = """🎯 What We're Solving: Regression Problem
We're predicting continuous blood nutrient levels (target variable) from 8 biomarker measurements (v1-v8). This is regression, not classification - we predict numerical values, not categories.

Real-World Application:
Doctors can input patient biomarker readings and instantly get predicted nutrient levels, enabling faster diagnosis without specialized testing.

� Four Critical Research Questions:
1. Laboratory Consistency: Do both labs produce similar results?
2. Data Approval: Can we safely combine lab data for modeling?
3. Model Development: Build reliable prediction system
4. Production Strategy: Deploy in real clinical environment

� Our Dataset Challenge:
160 blood samples from two laboratories (Lab 1: 100 samples, Lab 2: 60 samples). The key question: Are these laboratories measuring the same way, or do they have systematic differences that would make combining their data scientifically invalid?"""
    
    # Slide 3: Laboratory Comparison Results - CRITICAL FINDING
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Laboratory Comparison - CRITICAL FINDING"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = reject_color
    
    content = slide.placeholders[1]
    content.text = """🚨 SHOCKING DISCOVERY: Laboratories Are Fundamentally Different!

Our comprehensive statistical analysis revealed a critical data quality issue that would have led to unreliable models if not caught early.

Statistical Evidence of Systematic Bias:
We conducted rigorous tests (t-tests, Kolmogorov-Smirnov, Levene's tests) and found:
• 88.9% of features show significantly different means between labs
• 100% of features have different measurement precision
• Large effect sizes indicate substantial systematic bias

Critical Examples:
Lab 2 consistently measures 20-100% higher than Lab 1 across most biomarkers. For example, biomarker v1 shows Lab 2 values double those of Lab 1 (573.9 vs 279.5).

Business Impact:
This isn't random measurement error - it's systematic bias suggesting different calibration standards, procedures, or equipment. Combining this data would create an unreliable model that performs unpredictably.

EVIDENCE-BASED DECISION: REJECT combination (11.1% consistency vs 80% required)"""
    
    # Slide 4: Analysis Methodology Flowchart
    slide_layout = prs.slide_layouts[5]  # Blank layout for custom flowchart
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Why We Tried Combined Modeling First"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = secondary_color
    
    content = slide.placeholders[1]
    content.text = """🤔 Business Logic: Why Show the "Failed" Approach?

Natural Business Expectation:
"We have data from two labs - can't we use ALL our data together?" This is every stakeholder's first instinct: maximize data usage for better models.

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

KEY INSIGHT: ALL improvements made performance worse - systematic evidence that combining laboratories is fundamentally wrong."""
    
    # Slide 4: The Corrected Approach - Lab-Specific Success
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title  
    title.text = "Corrected Approach: Lab-Specific Modeling SUCCESS"
    title.text_frame.paragraphs[0].font.size = Pt(30)
    title.text_frame.paragraphs[0].font.color.rgb = success_color
    
    content = slide.placeholders[1]
    content.text = """✅ Lab-Specific Cross-Validation Methodology:

Why This Works:
Each laboratory has consistent measurement characteristics. By developing separate models, we respect each lab's unique calibration and avoid cross-contamination between different measurement systems.

Performance Results:
• Combined Dataset: R² = 0.347 (unreliable, inconsistent)
• Lab 1 Specific: R² = 0.52 (+50% improvement!)
• Lab 2 Specific: R² = 0.32 (clean model, needs more data)

Cross-Validation Approach:
- Lab 1: 5-fold CV within 100 Lab 1 samples only
- Lab 2: 5-fold CV within 60 Lab 2 samples only  
- Result: No cross-contamination, reliable performance estimates

Business Value:
This validates our rejection of the combined approach and provides a clear path forward with laboratory-aware deployment strategy."""
    
    # Slide 5: Key Machine Learning Insights
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Critical Machine Learning Lessons Learned"
    title.text_frame.paragraphs[0].font.size = Pt(30)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = """🧠 Three Fundamental Insights for AI Development:

1. Data Quality > Model Complexity
Clean, consistent data from a single source always outperforms sophisticated algorithms applied to mixed, inconsistent data. Our Lab 1 simple model (R² = 0.52) beat any complex model trained on combined data.

2. Statistical Validation Must Precede Modeling
Before any machine learning work begins, validate that your data sources are compatible. The time invested in statistical testing saved months of modeling work on an inappropriate dataset.

3. Progressive Improvement Can Systematically Fail
When ALL advanced techniques make performance worse, this indicates fundamental data incompatibility, not algorithmic limitations. This pattern is diagnostic of systematic bias in the underlying data.

Practical Application:
These principles apply beyond laboratory data to any multi-source machine learning project: different hospitals, sensors, time periods, or geographic regions."""
    
    # Slide 6: Business Impact & Value Creation
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Business Impact & Strategic Value"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = success_color
    
    content = slide.placeholders[1]
    content.text = """� Value Delivered to PT Forger:

Risk Prevention:
Avoided deployment of a model with 70% unexplained variance that would have failed in production, potentially damaging PT Forger's reputation and client trust.

Quality Insights:
Identified critical laboratory standardization needs, providing actionable recommendations for operational improvements that extend beyond this single project.

Methodology Validation:
Established a rigorous, evidence-based framework for multi-laboratory data analysis that can be applied to future projects, creating reusable intellectual property.

Scientific Credibility:
Demonstrated PT Forger's commitment to scientific rigor over deployment speed, positioning the company as a trustworthy AI partner in healthcare applications."""
    
    # Slide 7: Implementation Roadmap & Recommendations
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Strategic Implementation Roadmap"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = """🚀 Three-Phase Implementation Strategy:

IMMEDIATE ACTIONS (2-4 weeks):
Deploy separate Lab 1 and Lab 2 prediction models in production with clear laboratory identification systems. Investigate root causes of measurement differences through calibration audits and procedure reviews.

SHORT-TERM STRATEGY (1-3 months):  
Implement laboratory standardization efforts including unified protocols, cross-training of personnel, and inter-laboratory quality assurance programs. Collect additional data for Lab 2 (target: 200+ samples) to improve model performance.

LONG-TERM VISION (6-12 months):
Achieve complete laboratory harmonization through standardized procedures and equipment. Collect new harmonized dataset with unified measurement protocols. Develop single unified model post-standardization while maintaining the laboratory-aware deployment architecture as a fallback.

Success Metrics: Lab 1 model approaching production readiness (R² ≈ 0.5+), clear path for Lab 2 improvement, established quality control framework."""
    
    # Slide 8: Final Conclusions & Success Validation
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Conclusions: Successful Evidence-Based Analysis"
    title.text_frame.paragraphs[0].font.size = Pt(30)
    title.text_frame.paragraphs[0].font.color.rgb = success_color
    
    content = slide.placeholders[1]
    content.text = """✅ Project Success Metrics Achieved:

Data Quality Leadership:
Identified and addressed critical data quality issues before deployment, preventing potential model failures and establishing PT Forger as a leader in rigorous AI development.

Evidence-Based Methodology:
Created a reusable framework for multi-source data validation that can be applied across PT Forger's portfolio, demonstrating systematic approach to complex data science challenges.

Risk Mitigation Excellence:
Avoided deployment of unreliable models through proactive statistical validation, protecting company reputation and establishing trust with healthcare stakeholders.

Strategic Foundation:
Established clear path forward with laboratory standardization roadmap, creating foundation for scalable, reliable nutrient prediction system that serves PT Forger's long-term business objectives.

This analysis exemplifies successful application of rigorous data science methodology that prioritizes statistical validity and business value over technical convenience."""
    
    # Slide 8: Strategic Recommendations & Production Path Forward
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Strategic Recommendations & Production Path"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = """IMMEDIATE ACTIONS (Next 2 weeks):
✅ STOP combining laboratory data  
✅ Develop separate Lab 1 and Lab 2 models
✅ Investigate laboratory calibration differences
✅ Implement lab-specific quality controls

SHORT-TERM STRATEGY (1-3 months):
• Standardize laboratory procedures and calibration
• Create cross-laboratory validation protocols
• Develop lab harmonization procedures
• Deploy lab-specific models with proper validation

PRODUCTION IMPLEMENTATION OPTIONS:

Option A: Lab-Specific Deployment
• Deploy separate models for each laboratory
• Clear labeling of which model to use
• Laboratory-aware prediction system

Option B: Harmonization & Recalibration  
• Standardize lab procedures first
• Collect new harmonized dataset
• Develop unified model post-harmonization

RECOMMENDED: Start with Option A, evolve to Option B"""
    
    # Save presentation
    prs.save('d:/Project Collage/lippo-test/PT_Forger_Blood_Nutrient_Model_Analysis.pptx')
    print("✅ PowerPoint presentation saved successfully!")
    print("📂 Location: d:/Project Collage/lippo-test/PT_Forger_Blood_Nutrient_Model_Analysis.pptx")
    
    return prs

if __name__ == "__main__":
    create_enhanced_model_presentation()