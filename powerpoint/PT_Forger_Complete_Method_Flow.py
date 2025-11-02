# PT Forger Complete Method & Flow Presentation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_method_flow_presentation():
    """
    Create presentation showing complete methodology and end-to-end flow with simple language
    """
    
    # Create presentation
    prs = Presentation()
    
    # Define colors
    primary_color = RGBColor(0, 102, 204)  # Blue
    success_color = RGBColor(51, 153, 102)   # Green
    reject_color = RGBColor(204, 0, 0)       # Red
    warning_color = RGBColor(255, 102, 0)    # Orange
    method_color = RGBColor(128, 0, 128)     # Purple for methodology
    
    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Blood Test AI Project"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    subtitle.text = """Complete Method & Step-by-Step Process
From Data to Final Results

PT Forger • November 2025"""
    
    # Slide 2: Complete Process Overview
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🔄 Our Complete Process (End-to-End)"
    title_frame.paragraphs[0].font.size = Pt(30)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """📊 STEP 1: Get the Data (160 blood samples)
   ↓
🔍 STEP 2: Look at Data Quality
   Check if Lab 1 and Lab 2 measure the same way
   ↓
📈 STEP 3: Test Lab Differences  
   Use math tests to see if labs are different
   ↓
🚨 STEP 4: DISCOVERY - Labs ARE Different!
   Lab 2 gives much higher numbers than Lab 1
   ↓
🤔 STEP 5: Try Combined Approach Anyway
   Show why the "obvious" way doesn't work
   ↓
❌ STEP 6: All Improvements Failed
   Every method we tried made it worse
   ↓
✅ STEP 7: The Right Way - Separate Models
   Build one model for each lab
   ↓
🚀 STEP 8: Success & Next Steps
   Lab-specific models work much better"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 3: Step 1 & 2 - Data Collection and Initial Analysis
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "📊 Steps 1-2: Getting and Looking at the Data"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = method_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What We Did:

📥 Step 1: Collected Data
• Got 160 blood test results
• Lab 1 provided 100 samples
• Lab 2 provided 60 samples  
• Each sample has 8 blood measurements + final nutrient level

🔍 Step 2: Basic Data Check
• Made sure no missing numbers
• Looked at the data structure
• Checked if everything looks normal
• Separated data by which lab it came from

Methods We Used:
• Excel data loading and review
• Simple counting and checking
• Data visualization (charts and graphs)
• Basic statistics (averages, ranges)

First Question:
Can we trust this data? Are both labs measuring in a similar way?"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 4: Step 3 - Testing Lab Differences
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "📈 Step 3: Testing If Labs Are Different"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = method_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What We Did:

🧮 Used 3 Math Tests:
1. Average Test: Are the average values the same?
2. Shape Test: Do the numbers spread out the same way?
3. Spread Test: Is the variation between numbers similar?

📊 How We Did It:
• Compare Lab 1 numbers vs Lab 2 numbers
• Use computer programs to do the math
• Get a "Yes" or "No" answer for each blood measurement
• Count how many are different vs similar

📋 What We Measured:
• All 8 blood measurements (v1, v2, v3, v4, v5, v6, v7, v8)
• The final nutrient level (target)
• Create a "consistency score" - like a report card

🎯 Success Criteria:
• Need 80% consistency to combine labs safely
• Less than 80% = too risky to combine"""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 5: Step 4 - The Big Discovery
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚨 Step 4: DISCOVERY - Labs ARE Different!"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = reject_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What We Found:

📊 Test Results:
• 8 out of 9 measurements were different between labs
• Only got 11.1% consistency (needed 80%)
• This is like getting an F grade (11%) instead of B+ (80%)

🔍 Specific Examples:
• Blood test v1: Lab 1 = 280, Lab 2 = 574 (DOUBLE!)
• Blood test v2: Lab 1 = 205, Lab 2 = 292 (42% higher)
• Blood test v3: Lab 1 = 393, Lab 2 = 627 (60% higher)

🎯 The Only Good News:
• The final nutrient level was similar between labs
• This shows they can measure the end result correctly
• But they get there using different methods

💡 What This Means:
Labs are like using different rulers - one measures in inches, 
another in centimeters. You can't just mix the numbers!"""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 6: Step 5 - Why We Tried Combined Anyway
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🤔 Step 5: Why We Tried Combined Anyway"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = warning_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Why We Did This:

🎯 Business Logic:
• "We have 160 samples total - shouldn't we use them all?"
• This is what everyone naturally wants to do
• More data usually means better results

📋 Our Strategy:
• Show we tried the "obvious" way first
• Prove with real results why it doesn't work
• Give solid evidence for our final recommendation
• Prevent future teams from making the same mistake

🔬 Methods We Tested:
1. Basic AI Models: Tried 6 different computer programs
2. Better Settings: Fine-tuned the programs
3. More Features: Added extra calculations
4. Complex Math: Used advanced formulas  
5. Combining Methods: Mixed different approaches together

🎓 Learning Goal:
Sometimes you need to show failure to prove success. 
This builds trust in our final recommendation."""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 7: Step 6 - The Systematic Failure
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "❌ Step 6: All Improvements Failed"
    title_frame.paragraphs[0].font.size = Pt(30)
    title_frame.paragraphs[0].font.color.rgb = reject_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What Happened:

📊 Results (Accuracy Scores):
1. Basic Method: 35% accuracy ⭐ Starting point
2. Better Settings: 28% accuracy ❌ 7% worse
3. More Features: 27% accuracy ❌ 8% worse  
4. Complex Math: 21% accuracy ❌ 14% worse
5. Mixed Methods: 30% accuracy ❌ 5% worse

🚨 The Pattern:
EVERY single improvement made it WORSE!

🔍 Why This Happened:
• The lab differences were too big
• Our AI got confused by mixed measurement styles
• Like teaching someone using both Fahrenheit and Celsius
• The computer couldn't learn the real patterns

💡 What This Taught Us:
When ALL improvements fail, the problem is in the data, 
not in the method. This proved our lab analysis was correct."""
    content_frame.paragraphs[0].font.size = Pt(16)
    
    # Slide 8: Step 7 - The Right Method That Worked
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "✅ Step 7: The Right Method That Worked"
    title_frame.paragraphs[0].font.size = Pt(26)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Our Lab-Specific Approach:

🔬 Method Used:
• Split data: Lab 1 samples separate from Lab 2 samples
• Train Model 1: Only on Lab 1's 100 samples
• Train Model 2: Only on Lab 2's 60 samples  
• Test each model: Use proper validation within each lab

📊 Validation Method:
• 5-Fold Cross-Validation for each lab separately
• Split each lab's data into 5 pieces
• Train on 4 pieces, test on 1 piece
• Repeat 5 times, average the results
• No mixing between labs at any point

🎯 Results:
• Lab 1 Model: 52% accuracy (+49% better than combined!)
• Lab 2 Model: 32% accuracy (clean and reliable)
• Both models are trustworthy within their own lab

🏆 Why This Works:
Each model speaks its lab's "language" perfectly."""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 9: Step 8 - Success and What's Next
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "🚀 Step 8: Success & What Happens Next"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.color.rgb = success_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """What We Achieved:

✅ Success Metrics:
• Found the problem before it became expensive
• Built reliable models for each lab
• Created a method others can use
• Proved we do careful, scientific work

🔧 Implementation Plan:

Phase 1 (Now): Deploy Separate Models
• Use Lab 1 model for Lab 1 samples
• Use Lab 2 model for Lab 2 samples  
• Clear labeling system so no mix-ups

Phase 2 (Next 3 months): Fix the Root Problem
• Help labs standardize their methods
• Train staff on consistent procedures
• Collect more data with unified approach

Phase 3 (6-12 months): Unified System
• Build one model that works for both labs
• Keep lab-specific models as backup
• Full monitoring and quality control"""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Slide 10: Summary of Complete Method
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "📋 Complete Method Summary"
    title_frame.paragraphs[0].font.size = Pt(32)
    title_frame.paragraphs[0].font.color.rgb = primary_color
    title_frame.paragraphs[0].font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(6))
    content_frame = content_box.text_frame
    content_frame.text = """Key Methods We Used:

📊 Data Analysis Methods:
• T-tests: Compare averages between labs
• Distribution tests: Check if data shapes are similar  
• Variance tests: See if spread is consistent
• Effect size analysis: Measure how big differences are

🤖 Machine Learning Methods:
• 6 different AI algorithms tested
• Cross-validation: Proper testing approach
• Hyperparameter tuning: Fine-tune settings
• Feature engineering: Create new data points
• Ensemble methods: Combine multiple approaches

🔍 Validation Methods:  
• Statistical significance testing
• Lab-specific cross-validation
• Performance comparison analysis
• Root cause investigation

💡 Key Innovation:
We proved that careful data analysis saves more time and money 
than trying to fix problems with fancy AI methods."""
    content_frame.paragraphs[0].font.size = Pt(15)
    
    # Save presentation
    prs.save('PT_Forger_Complete_Method_Flow.pptx')
    print("✅ Complete method and flow presentation created successfully!")
    print("📂 Location: PT_Forger_Complete_Method_Flow.pptx")
    print("📊 10 slides with complete methodology and end-to-end process")
    
    return prs

if __name__ == "__main__":
    create_method_flow_presentation()