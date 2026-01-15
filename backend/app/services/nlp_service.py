from typing import Dict, Optional
from ..models.requirement import RequirementCategory


class NLPService:
    def __init__(self):
        """Initialize the NLP service with spaCy model."""
        self.nlp = None
        self._load_model()

    def _load_model(self):
        """Lazy load the spaCy model."""
        try:
            import spacy
            self.nlp = spacy.load('en_core_web_sm')
        except (ImportError, OSError) as e:
            print(f"Warning: SpaCy model not available: {e}")
            print("NLP features will be limited to keyword-based categorization only.")

    def categorize_requirement(self, requirement: str) -> RequirementCategory:
        """
        Categorize a requirement as mandatory, optional, or unknown.
        Based on the presence of modal verbs.
        """
        requirement_lower = requirement.lower()
        if 'must' in requirement_lower or 'shall' in requirement_lower:
            return RequirementCategory.MANDATORY
        elif 'should' in requirement_lower or 'could' in requirement_lower:
            return RequirementCategory.OPTIONAL
        else:
            return RequirementCategory.UNKNOWN

    def extract_breakdown(self, text: str) -> Dict[str, Optional[str]]:
        """
        Extract actor, verb, and entity from the requirement text.
        Uses spaCy dependency parsing to identify key components.
        """
        breakdown = {
            'actor': None,
            'verb': None,
            'entity': None
        }

        if self.nlp is None:
            return breakdown

        doc = self.nlp(text)

        for token in doc:
            if token.dep_ == 'nsubj':  # Subject of the sentence
                breakdown['actor'] = token.text
            elif token.dep_ == 'ROOT':  # Main verb
                breakdown['verb'] = token.text
            elif token.dep_ == 'dobj':  # Direct object
                breakdown['entity'] = token.text

        return breakdown

    def analyze_requirement(self, text: str) -> Dict[str, any]:
        """
        Perform complete analysis of a requirement.
        Returns category, actor, verb, and entity.
        """
        category = self.categorize_requirement(text)
        breakdown = self.extract_breakdown(text)

        return {
            'category': category,
            'actor': breakdown['actor'],
            'verb': breakdown['verb'],
            'entity': breakdown['entity']
        }


# Singleton instance
nlp_service = NLPService()
