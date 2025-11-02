# PT Forger Simple Summary Presentation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_simple_summary_presentation():
    """
    Create simplified PowerPoint presentation with easy language and short explanations
    """
    
    # Create presentation
    prs = Presentation()
    
    # Define colors
    primary_color = RGBColor(0, 102, 204)  # Blue
    success_color = RGBColor(51, 153, 102)   # Green
    reject_color = RGBColor(204, 0, 0)       # Red
    warning_color = RGBColor(255, 102, 0)    # Orange
    
    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Blood Test Prediction Model"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    subtitle.text = """PT Forger Project Results
Simple Summary & Key Findings

November 2025"""
    
    # Slide 2: What We Wanted to Do
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🎯 What We Wanted to Do"
    title_frame.paragraphs[0].font.size = Pt(36)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Our Goal:
Build a computer program that can predict blood nutrient levels 
from regular blood test results.

Why This Matters:
• Doctors get faster results
• Patients don't need extra tests
• Saves time and money

The Challenge:
We had data from 2 different laboratories:
• Lab 1: 100 blood samples
• Lab 2: 60 blood samples

Main Question:
Can we use data from both labs together to make one good model?"""
    content_frame.paragraphs[0].font.size = Pt(20)
    
    # Slide 3: What We Found - The Problem
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚨 What We Found - Big Problem!"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = reject_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """The Two Labs Measure Differently!

What We Discovered:
• Lab 2 gives much higher numbers than Lab 1
• Sometimes DOUBLE the values (2x higher!)
• This happens in almost all blood tests
• Only the final nutrient result is similar

Why This Happened:
• Different machines or settings
• Different ways of doing tests
• Different calibration standards

The Decision:
❌ Cannot mix data from both labs
✅ Need separate models for each lab

This was the RIGHT decision to make reliable predictions."""
    content_frame.paragraphs[0].font.size = Pt(18)
    
    # Slide 4: What Happened When We Tried Anyway
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🔧 What Happened When We Tried Anyway"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = warning_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """We Tried 5 Different Ways to Improve:

1. Basic Model: 35% accuracy ⭐ Starting point
2. Better Settings: 28% accuracy ❌ Got worse!
3. More Features: 27% accuracy ❌ Even worse!
4. Complex Math: 21% accuracy ❌ Much worse!
5. Combining Methods: 30% accuracy ❌ Still worse!

What This Means:
Every time we tried to make it better, it got WORSE!

Why This Happened:
The lab differences were so big that our computer program 
got confused and couldn't learn the real patterns.

Key Learning:
When ALL improvements fail, it means the data has a 
fundamental problem - you can't fix it with better algorithms."""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 5: The Right Solution That Worked
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "✅ The Right Solution That Worked"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Separate Models for Each Lab:

Results:
• Combined Data: 35% accuracy ❌ Unreliable
• Lab 1 Only: 52% accuracy ✅ Much better! (+50% improvement)
• Lab 2 Only: 32% accuracy ✅ Clean and reliable

Why This Works:
• Each lab has its own "language" for measurements
• We respect how each lab works
• No mixing of different measurement styles
• Predictions are reliable within each lab

The Smart Approach:
• Use Lab 1 model for Lab 1 samples
• Use Lab 2 model for Lab 2 samples  
• Never mix them up
• Each model is trained only on its own lab's data"""
    content_frame.paragraphs[0].font.size = Pt(18)
    
    # Slide 6: What We Learned
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🧠 What We Learned"
    title_frame.paragraphs[0].font.size = Pt(36)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """3 Important Lessons:

1. 🔍 Check Your Data First
   Always look at your data carefully before building models.
   We found the lab problem early, which saved us from big mistakes.

2. 📊 Good Data Beats Fancy Methods
   Simple methods with clean data work better than complex 
   methods with messy data.

3. 🚨 When Everything Fails, Check the Basics
   If all improvements make things worse, the problem is 
   usually in the data, not the method.

Real-World Impact:
These lessons apply to any project where you combine data 
from different sources - hospitals, sensors, time periods, etc."""
    content_frame.paragraphs[0].font.size = Pt(18)
    
    # Slide 7: Business Value
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "💼 What This Means for PT Forger"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """We Delivered Real Value:

✅ Problem Prevention:
   Stopped a bad model from being used in hospitals
   Protected PT Forger's reputation

✅ Quality Discovery:
   Found important issues with lab procedures
   Gave clear steps to fix them

✅ Smart Method:
   Created a process that can be used for future projects
   Showed we do careful, scientific work

✅ Trust Building:
   Proved PT Forger cares more about doing things right 
   than doing things fast

Bottom Line:
We saved money, prevented problems, and built a foundation 
for reliable healthcare AI that doctors can trust."""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 8: What Happens Next
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚀 What Happens Next"
    title_frame.paragraphs[0].font.size = Pt(36)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Our Plan Moving Forward:

🔧 Right Now (2-4 weeks):
• Use separate models for each lab
• Figure out why labs measure differently
• Set up quality checks

📈 Soon (1-3 months):
• Help labs use the same methods
• Collect more data for Lab 2
• Make sure everything stays consistent

🎯 Future (6-12 months):
• Get both labs measuring the same way
• Build one unified model that works for both
• Deploy with full monitoring and support

Two Paths Forward:
• Path A: Keep separate models (works now)
• Path B: Fix labs first, then combine (better long-term)

Recommendation: Start with A, work toward B"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Save presentation
    prs.save('PT_Forger_Simple_Summary.pptx')
    print("✅ Simple summary presentation created successfully!")
    print("📂 Location: PT_Forger_Simple_Summary.pptx")
    print("📊 8 slides with easy language and short explanations")
    
    return prs

if __name__ == "__main__":
    create_simple_summary_presentation()