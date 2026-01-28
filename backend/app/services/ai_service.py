import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from textblob import TextBlob
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        # Initialize lead scoring model (simplified - in production, train on real data)
        self.lead_model = None
        self.label_encoders = {}
        self._initialize_models()
    
    def _initialize_models(self):
        """Initialize ML models with sample training data"""
        # This is a simplified version - in production, load from saved model
        self.lead_model = RandomForestClassifier(n_estimators=100, random_state=42)
        
        # Sample training data for lead scoring
        # Features: [source_encoded, expected_value_normalized, has_company]
        X_train = np.array([
            [0, 0.8, 1],  # website, high value, has company
            [1, 0.6, 1],  # email, medium value, has company
            [2, 0.3, 0],  # ads, low value, no company
            [0, 0.9, 1],
            [1, 0.5, 0],
        ])
        y_train = np.array([85, 70, 40, 90, 55])  # Sample scores
        
        self.lead_model.fit(X_train, y_train)
    
    def calculate_lead_score(self, lead) -> float:
        """Calculate AI-based lead score (0-100)"""
        try:
            # Encode source
            source_mapping = {
                'website': 0,
                'email': 1,
                'ads': 2,
                'referral': 3,
                'other': 4
            }
            source_encoded = source_mapping.get(lead.source.value, 0)
            
            # Normalize expected value (assuming max is 100000)
            expected_value_norm = min(lead.expected_value / 100000.0, 1.0) if lead.expected_value else 0.0
            
            # Has company (1 or 0)
            has_company = 1 if lead.company else 0
            
            # Predict score
            features = np.array([[source_encoded, expected_value_norm, has_company]])
            score = self.lead_model.predict(features)[0]
            
            # Ensure score is between 0-100
            return max(0, min(100, float(score)))
        except Exception as e:
            # Fallback score
            return 50.0
    
    def analyze_sentiment(self, text: str) -> dict:
        """Analyze sentiment of text (Positive, Neutral, Negative)"""
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = "positive"
            elif polarity < -0.1:
                sentiment = "negative"
            else:
                sentiment = "neutral"
            
            return {
                "sentiment": sentiment,
                "polarity": float(polarity),
                "confidence": abs(polarity)
            }
        except Exception as e:
            return {
                "sentiment": "neutral",
                "polarity": 0.0,
                "confidence": 0.0
            }
    
    def predict_churn_risk(self, customer_data: dict) -> int:
        """Predict churn risk score (0-100, higher = more risk)"""
        try:
            # Simplified churn prediction based on:
            # - Last interaction days
            # - Total interactions
            # - Status
            # - Sentiment of last interaction
            
            last_interaction_days = customer_data.get('last_interaction_days', 90)
            total_interactions = customer_data.get('total_interactions', 0)
            status = customer_data.get('status', 'active')
            last_sentiment = customer_data.get('last_sentiment_polarity', 0.0)
            
            # Calculate risk score
            risk = 0
            
            # Days since last interaction
            if last_interaction_days > 60:
                risk += 40
            elif last_interaction_days > 30:
                risk += 20
            
            # Low interaction count
            if total_interactions < 3:
                risk += 20
            
            # Status
            if status == 'inactive':
                risk += 30
            
            # Negative sentiment
            if last_sentiment < -0.2:
                risk += 20
            
            return min(100, risk)
        except Exception as e:
            return 50
    
    def generate_sales_content(self, prompt: str, context: Optional[dict] = None) -> str:
        """Generate sales content using AI (GPT-style)"""
        try:
            # In production, use OpenAI API
            # For now, return template-based response
            
            if "follow-up" in prompt.lower() or "follow up" in prompt.lower():
                days = context.get('days_since_contact', 5) if context else 5
                customer_name = context.get('customer_name', 'valued client') if context else 'valued client'
                
                return f"""Subject: Following Up on Our Conversation

Dear {customer_name},

I wanted to follow up on our conversation from {days} days ago. I hope you've had a chance to review the information we discussed.

I'm here to answer any questions you might have and help move things forward. Would you be available for a quick call this week?

Looking forward to hearing from you.

Best regards,
Sales Team"""
            
            elif "meeting summary" in prompt.lower():
                return """Meeting Summary:
- Discussed product features and benefits
- Addressed key questions and concerns
- Next steps: Follow up with proposal
- Timeline: Review within 1 week"""
            
            else:
                return f"Generated content based on: {prompt}"
        
        except Exception as e:
            return "Error generating content. Please try again."
