# PT Forger Bullet Point Summary Presentation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_bullet_summary_presentation():
    """
    Create concise PowerPoint presentation with bullet point format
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
    
    title.text = "PT Forger Blood Nutrient Prediction"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    subtitle.text = """Executive Summary & Key Findings
Laboratory Analysis & Model Development

Data Science Team • November 2025"""
    
    # Slide 2: Research Questions & Results
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🎯 Research Questions & Results"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """1. ❌ Laboratory Consistency: FAILED (11.1% consistency)
   • 8/9 features significantly different between labs
   • 100% of features have different variances
   • Lab 2 measures 20-100% higher than Lab 1

2. ❌ Data Combination: REJECTED (systematic differences)
   • Cannot combine laboratory data safely
   • Systematic bias detected across measurements
   • Evidence-based rejection decision

3. ✅ Model Development: Lab-specific approach successful
   • Lab 1 Model: R² ≈ 0.52 (+50% improvement)
   • Lab 2 Model: R² ≈ 0.32 (clean, needs more data)
   • Combined Model: R² = 0.347 (unreliable)

4. ✅ Production Strategy: Laboratory-aware deployment
   • Deploy separate models for each laboratory
   • Clear identification system required
   • Future harmonization pathway established"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 3: Progressive Improvement Failure
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚨 Progressive Improvement Analysis"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = reject_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """ALL Advanced Techniques Made Performance WORSE:

• Baseline Models: R² = 0.347 (Gradient Boosting)
• Hyperparameter Optimization: R² = 0.285 (-18% worse)
• Enhanced Feature Engineering: R² = 0.271 (-22% worse)  
• Polynomial Features: R² = 0.207 (-40% worse)
• Ensemble Methods: R² = 0.303 (-13% worse)

Root Causes:
• Laboratory systematic bias dominates signal
• Small dataset (160 samples) can't support complexity
• High multicollinearity between biomarkers
• Overfitting: Training R² = 0.96, Test R² = 0.35

Key Insight:
Systematic failure validates statistical analysis - 
laboratories cannot be combined"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 4: Lab-Specific Success
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "✅ Lab-Specific Modeling Success"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Performance Comparison:

Approach               Dataset Size    Best R²    Improvement
Combined Dataset       160             0.347      Baseline
Lab 1 Specific         100             0.520      +49.9%
Lab 2 Specific         60              0.320      -7.8%

Cross-Validation Methodology:
• Lab 1: 5-fold CV within 100 Lab 1 samples only
• Lab 2: 5-fold CV within 60 Lab 2 samples only
• No cross-contamination between laboratories

Key Benefits:
• Respects laboratory measurement characteristics
• Reliable performance within each lab context
• Validates rejection of combined approach
• Clear path forward for deployment"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 5: Key Technical Insights
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🧠 Key Machine Learning Insights"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What Worked:
• ✅ Systematic laboratory comparison with statistical testing
• ✅ Data-driven decision making based on evidence
• ✅ Recognition of data quality issues before deployment
• ✅ Lab-specific modeling when combination failed
• ✅ Proper cross-validation and performance evaluation

Critical Mistakes Avoided:
• ❌ Combining incompatible datasets without validation
• ❌ Deploying unreliable combined model
• ❌ Ignoring systematic differences between data sources
• ❌ Over-engineering features on small datasets

Key Learnings:
1. Data Quality > Model Complexity
2. Statistical Validation First
3. Domain-Specific Considerations Critical
4. Small Dataset Limitations Require Simple Approaches
5. Systematic Bias Detection Prevents Production Failures"""
    content_frame.paragraphs[0].font.size = Pt(14)
    
    # Slide 6: Business Impact
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "💼 Business Impact & Value"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Value Delivered:
• Risk Prevention: Avoided deployment of unreliable model
• Quality Insights: Identified laboratory standardization needs
• Methodology Validation: Established reusable framework
• Scientific Credibility: Demonstrated rigorous AI development

Success Metrics Achieved:
• ✅ Identified critical data quality issues before deployment
• ✅ Prevented unreliable model deployment (saved reputation)
• ✅ Established evidence-based methodology
• ✅ Created clear path for laboratory standardization
• ✅ Demonstrated scientific rigor in AI development

Cost-Benefit Analysis:
• Cost: Additional laboratory standardization efforts
• Benefit: Prevented unreliable clinical predictions
• ROI: Foundation for scalable, reliable prediction system
• Strategic: PT Forger positioned as trustworthy AI partner"""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 7: Implementation Roadmap
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚀 Implementation Roadmap"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """IMMEDIATE ACTIONS (2-4 weeks):
• Deploy lab-specific models in production
• Investigate laboratory calibration differences  
• Implement quality control protocols
• Review calibration procedures and instrument validation

SHORT-TERM STRATEGY (1-3 months):
• Standardize laboratory procedures and measurement protocols
• Cross-train laboratory personnel on unified protocols
• Collect additional data for Lab 2 (target: 200+ samples)
• Implement inter-laboratory quality assurance programs

LONG-TERM VISION (6-12 months):
• Achieve laboratory harmonization through standardization
• Collect new harmonized dataset with unified protocols
• Develop single unified model post-standardization
• Scale to production with full monitoring and alerting

Production Options:
• Option A: Lab-specific deployment (immediate)
• Option B: Harmonization & recalibration (future)"""
    content_frame.paragraphs[0].font.size = Pt(14)
    
    # Slide 8: Final Summary
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "📋 Executive Summary"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Key Findings Summary:
• ❌ Laboratory data cannot be combined (11.1% consistency)
• ✅ Lab-specific models show significant improvement
• 🚨 All advanced techniques failed on combined data
• ✅ Evidence-based approach prevents production failures

Performance Results:
• Combined Model: R² = 0.347 (unreliable)
• Lab 1 Specific: R² = 0.52 (+50% improvement)
• Lab 2 Specific: R² = 0.32 (needs more data)

Strategic Outcomes:
• Scientific rigor demonstrated over deployment speed
• Reusable methodology for multi-laboratory projects  
• Clear roadmap for laboratory standardization
• PT Forger positioned as trustworthy healthcare AI partner

Next Steps:
• Deploy lab-aware prediction system
• Implement laboratory harmonization program
• Establish quality control and monitoring framework"""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Save presentation
    prs.save('PT_Forger_Executive_Summary.pptx')
    print("✅ Executive bullet point presentation created successfully!")
    print("📂 Location: PT_Forger_Executive_Summary.pptx")
    print("📊 8 slides with concise bullet point format")
    
    return prs

if __name__ == "__main__":
    create_bullet_summary_presentation()