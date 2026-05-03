"""
Custom ELIZA-style Chatbot
CMPG 313 - AI Assignment
"""

import re
import random

class ElizaChatbot:
    def __init__(self):
        # Modified rules with pattern matching and responses
        # Each rule contains: (regex pattern, [list of possible responses])
        
        self.rules = [
            # Rule 1: Greetings
            (r'hello|hi|hey|good morning|good afternoon', [
                "Hello. How are you feeling today?",
                "Hi there. Tell me what's on your mind.",
                "Greetings. How can I help you today?"
            ]),
            
            # Rule 2: Name detection
            (r'my name is (\w+)|i am (\w+)|i\'m (\w+)', [
                "Nice to meet you, {}. How can I help you?",
                "Hello {}. What brings you here today?",
                "Thanks for telling me your name, {}. Please continue."
            ]),
            
            # Rule 3: Feeling statements
            (r'i feel (.*)|i\'m feeling (.*)', [
                "Why do you feel {}?",
                "Tell me more about feeling {}.",
                "Does feeling {} affect your daily life?",
                "How long have you been feeling {}?"
            ]),
            
            # Rule 4: "I am" statements (non-name)
            (r'i am (.*) but (.*)|i am (.*)', [
                "Why do you say you are {}?",
                "How long have you been {}?",
                "What makes you think you are {}?"
            ]),
            
            # Rule 5: Tired/sleep related
            (r'i am tired|i\'m tired|i need sleep|i need more sleep', [
                "Lack of sleep often affects mood. Tell me more about your sleep schedule.",
                "When did you last get a good night's rest?",
                "How many hours of sleep do you usually get?"
            ]),
            
            # Rule 6: Needs and desires
            (r'i need (.*)', [
                "Why do you need {}?",
                "What would having {} change for you?",
                "How important is {} to you right now?"
            ]),
            
            # Rule 7: Because statements (causal)
            (r'because (.*)', [
                "I see. Is that the real reason?",
                "Does {} explain everything?",
                "What else contributes to this situation?"
            ]),
            
            # Rule 8: Family relationships
            (r'mother|mom|father|dad|parent', [
                "Tell me more about your family relationships.",
                "How does that family member affect your feelings?",
                "What is your relationship like with them?"
            ]),
            
            # Rule 9: Exams/stress related
            (r'exam|test|study|assignment', [
                "Exams can be stressful. What specifically worries you most?",
                "How are you preparing for your exams?",
                "Have you tried breaking your study into smaller tasks?"
            ]),
            
            # Rule 10: Strict people
            (r'strict|demanding|controlling', [
                "In what ways is that person strict?",
                "How do you usually react to strictness?",
                "Do you feel the strictness is reasonable?"
            ]),
            
            # Rule 11: Negative emotions
            (r'stressed|anxious|worried|nervous', [
                "Stress is common. What is the main source of your stress?",
                "Have you tried any relaxation techniques?",
                "Let's talk more about what's making you feel this way."
            ]),
            
            # Rule 12: Exit commands
            (r'quit|bye|goodbye|exit|end', [
                "Goodbye! Take care of yourself.",
                "Thanks for chatting. I hope you feel better. Bye!",
                "Farewell! Remember, talking helps. Goodbye."
            ]),
        ]
        
        # Fallback responses when no pattern matches
        self.fallback_responses = [
            "Interesting. Please tell me more.",
            "I see. What else comes to mind?",
            "How does that make you feel?",
            "Can you elaborate on that?",
            "Why do you say that?",
            "Tell me more about your situation."
        ]
        
        # Conversation memory (simple)
        self.last_topic = None
    
    def extract_name(self, text):
        """Extract name from various patterns"""
        # Pattern for "my name is X"
        match = re.search(r'my name is (\w+)', text, re.IGNORECASE)
        if match:
            return match.group(1)
        
        # Pattern for "I am X" or "I'm X" (if X is likely a name)
        match = re.search(r'i am (\w+)|i\'m (\w+)', text, re.IGNORECASE)
        if match:
            name = match.group(1) or match.group(2)
            # Assume capitalized or short words are names
            if name and (name[0].isupper() or len(name) < 8):
                return name
        
        return None
    
    def respond(self, user_input):
        """Generate response based on pattern matching rules"""
        user_input_lower = user_input.lower().strip()
        
        # Check for name extraction separately
        name = self.extract_name(user_input)
        if name and len(name) > 1:
            return random.choice([
                f"Nice to meet you, {name}. How can I help you today?",
                f"Hello {name}. What's on your mind?",
                f"Thanks for sharing your name, {name}. Please continue."
            ])
        
        # Check each rule pattern in order
        for pattern, responses in self.rules:
            match = re.match(pattern, user_input_lower)
            if match:
                self.last_topic = pattern
                response = random.choice(responses)
                
                # Fill in captured groups (like feelings or needs)
                if match.groups():
                    # Get the first non-None captured group
                    captured = next((g for g in match.groups() if g is not None), "")
                    if captured:
                        response = response.format(captured)
                
                return response
        
        # Special handling for short inputs
        if len(user_input_lower.split()) <= 2:
            return random.choice([
                "Tell me more about that.",
                "Why do you mention that?",
                "How does that relate to how you're feeling?"
            ])
        
        # No pattern matched - use fallback
        return random.choice(self.fallback_responses)
    
    def chat(self):
        """Run the interactive chatbot session"""
        print("=" * 60)
        print("ELIZA Chatbot - Custom Rule-Based Version")
        print("=" * 60)
        print("Type 'quit' to exit the conversation")
        print("-" * 60)
        print("ELIZA: Hello! I'm ELIZA, a rule-based chatbot.")
        print("ELIZA: How are you feeling today?")
        print("-" * 60)
        
        conversation_history = []
        
        while True:
            user_input = input("You: ").strip()
            
            if not user_input:
                print("ELIZA: Please say something.")
                continue
            
            conversation_history.append(f"You: {user_input}")
            
            # Check for exit command
            if user_input.lower() in ['quit', 'bye', 'goodbye', 'exit']:
                response = self.respond(user_input)
                print(f"ELIZA: {response}")
                print("-" * 60)
                print("Conversation ended. Goodbye!")
                break
            
            # Generate response
            response = self.respond(user_input)
            conversation_history.append(f"ELIZA: {response}")
            
            print(f"ELIZA: {response}")
            print("-" * 60)
        
        return conversation_history


def run_test_suite():
    """Test the chatbot with all suggested prompts"""
    print("\n" + "=" * 60)
    print("TESTING ELIZA WITH SUGGESTED PROMPTS")
    print("=" * 60)
    
    bot = ElizaChatbot()
    
    test_prompts = [
        "Hello",
        "My name is David",
        "I feel stressed",
        "I am tired",
        "Because I have exams",
        "My mother is strict",
        "I need more sleep",
        "quit"
    ]
    
    results = []
    for prompt in test_prompts:
        print(f"\nYou: {prompt}")
        response = bot.respond(prompt)
        print(f"ELIZA: {response}")
        results.append((prompt, response))
        print("-" * 40)
    
    return results


if __name__ == "__main__":
    print("\nChoose mode:")
    print("1. Interactive chat")
    print("2. Run test suite with all suggested prompts")
    
    choice = input("\nEnter 1 or 2: ").strip()
    
    if choice == "2":
        run_test_suite()
    else:
        bot = ElizaChatbot()
        bot.chat()