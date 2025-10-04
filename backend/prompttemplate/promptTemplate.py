# Here we will keep the prompt techniques 

class PromptTemplates:
    """
    Collection of prompt templates for different scenarios
    """

    # 1. Zero-shot Technique

    @staticmethod
    def get_zero_shot_promopts():
        """Simple zero-shot prompts (No examples)"""
        return {
            "customer_support": {
                "prompt": "Classify this customer email and determine its priority: \n\nEmai: '{data}' \n\nProvide the category and the priority level.",
                "system": "You are a customer support specialist."
            },
            "sentiment_analysis": {
                "prompt": "Analyse the sentiment of this product review: \n\nReview: '{data}'\n\nWhat is the overall sentiment?",
                "system": "You are a sentiment analysis expert."
            },
            "data_extraction": {
                "prompt": "Extract the key information from the resume text:\n\nText: '{data}'\n\nProvide the person's details",
                "system": "You are a data extraction specialist."
            }
        }

    # 2. Few-shot Technique
    
    @staticmethod
    def get_few_shot_prompts():
        """Structured few shot prompts with examples."""
        return{
            "customer_support": {
                "prompt": """You are a customer support specialist. Classify emails into categories and assign priority levels.

Output format: Category: [CATEGORY] | Priority: [HIGH/MEDIUM/LOW] | Reason: [BRIEF_EXPLANATION]

Examples:
Email: "I can't access my account and I have an important meeting in 2 hours!"
Output: Category: Technical Issue | Priority: HIGH | Reason: Time-sensitive access problem affecting work

Email: "What are your business hours?"
Output: Category: General Inquiry | Priority: LOW | Reason: Simple informational request

Now classify this email:
Email: '{data}'
Output:""",
                "system": "You are a professional customer support specialist."
            },
            
            "sentiment_analysis": {
                "prompt": """You are a sentiment analysis expert. Analyze product reviews and provide structured feedback.

Output format: Sentiment: [POSITIVE/NEGATIVE/NEUTRAL] | Confidence: [HIGH/MEDIUM/LOW] | Key Points: [MAIN_POINTS]

Examples:
Review: "This product changed my life! Amazing quality and fast shipping."
Output: Sentiment: POSITIVE | Confidence: HIGH | Key Points: Exceptional quality, excellent shipping speed

Review: "Terrible quality, broke after one week. Waste of money."
Output: Sentiment: NEGATIVE | Confidence: HIGH | Key Points: Poor durability, quality issues

Now analyze this review:
Review: '{data}'
Output:""",
                "system": "You are an expert in sentiment analysis."
            },
            
            "data_extraction": {
                "prompt": """You are a data extraction specialist. Extract structured information from resume text.

Output format: Name: [NAME] | Position: [TITLE] | Company: [COMPANY] | Experience: [YEARS] | Education: [DEGREE_SCHOOL] | Contact: [EMAIL/PHONE]

Examples:
Text: "Mark Johnson, Senior Developer at Apple, 5 years experience, MIT Computer Science graduate, mark.j@email.com"
Output: Name: Mark Johnson | Position: Senior Developer | Company: Apple | Experience: 5 years | Education: Computer Science, MIT | Contact: mark.j@email.com

Text: "Lisa Chen, Marketing Director, 8 years at Facebook, MBA from Wharton, phone: 555-0123"
Output: Name: Lisa Chen | Position: Marketing Director | Company: Facebook | Experience: 8 years | Education: MBA, Wharton | Contact: 555-0123

Now extract information from:
Text: '{data}'
Output:""",
                "system": "You are a professional data extraction specialist."
            }
        }
        
    @staticmethod
    def get_sample_data():
        """Sample data for testing different scenarios."""
        return {
            "customer_support": [
                "Hi, I've been trying to log into my account for 3 days but keep getting an error message. This is really frustrating as I need to access my files for work. Please help ASAP!",
                "Hello, I'd like to know more about your premium features. What's included in the subscription?",
                "My payment failed yesterday and now my account is suspended. I need this resolved immediately as I have a presentation tomorrow!"
            ],
            "sentiment_analysis": [
                "This product is absolutely amazing! The quality exceeded my expectations and the customer service was outstanding. Highly recommend!",
                "The item arrived damaged and the return process was a nightmare. Very disappointed with this purchase.",
                "It's okay, not great but not terrible either. Does what it's supposed to do but nothing special."
            ],
            "data_extraction": [
                "John Smith is a Senior Software Engineer with 8 years of experience at Microsoft. He graduated from Stanford University with a Computer Science degree in 2015. Contact: john.smith@email.com, (555) 123-4567",
                "Marketing Manager Sarah Johnson, MBA from Harvard Business School, 6 years at Google, specialized in digital marketing campaigns. Phone: 555-987-6543"
            ]
        }
    
    @staticmethod
    def get_sample_resume():
        """Sample resume for demonstration."""
        return """JOHN ANDERSON
Senior Software Engineer

Email: john.anderson@email.com
Phone: (555) 123-4567
LinkedIn: linkedin.com/in/johnanderson

EXPERIENCE
Senior Software Engineer | Google Inc. | 2019 - Present
• Lead a team of 5 developers in building scalable web applications
• Developed microservices architecture serving 10M+ users daily

Software Engineer | Microsoft Corporation | 2016 - 2019
• Built cloud-based solutions for enterprise clients
• Improved system performance by 40% through optimization

EDUCATION
Master of Science in Computer Science
Stanford University | 2014 - 2016

SKILLS
• Programming: Python, Java, C#, JavaScript
• Cloud: AWS, Azure, Google Cloud Platform"""