"""
spaCy-based vocabulary builder and description matcher.
Builds custom vocabulary from item descriptions for intelligent search.
"""

import spacy
from rapidfuzz import fuzz, process
import pandas as pd
from collections import Counter
from app.logger import logging


class VocabularyBuilder:
    """Build and manage inventory-specific vocabulary using spaCy."""
    
    def __init__(self):
        """Initialize spaCy model."""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("📥 Downloading spaCy model...")
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
            self.nlp = spacy.load("en_core_web_sm")
        
        self.vocabulary = {
            "brands": set(),  
            "part_types": set(),
            "specifications": set(),
            "materials": set(),
            "common_terms": Counter()
        }
        print(self.vocabulary)
    def build_vocabulary_from_descriptions(self, descriptions):
        """
        Build vocabulary from item descriptions.
        
        Args:
            descriptions: List of description strings
        
        Returns:
            Dictionary of vocabulary categories
        """
        print("🔨 Building vocabulary from descriptions...")
        
        
        for desc in descriptions:
            if pd.isna(desc):
                continue
            
            # Process with spaCy
            doc = self.nlp(str(desc))
            
            # Extract brands (ORGS and proper nouns)
            for ent in doc.ents:
                if ent.label_ == "ORG":
                    self.vocabulary["brands"].add(ent.text.upper())
            
            # Extract important nouns (part types)
            for token in doc:
                if token.pos_ in ["NOUN", "PROPN"] and len(token.text) > 2:
                    self.vocabulary["part_types"].add(token.text.upper())
                    self.vocabulary["common_terms"][token.text.upper()] += 1
            
            # Extract specifications (numbers with units)
            for token in doc:
                if token.like_num or token.is_digit:
                    # Look for adjacent units
                    if token.i + 1 < len(doc):
                        next_token = doc[token.i + 1]
                        spec = f"{token.text}{next_token.text}".upper()
                        self.vocabulary["specifications"].add(spec)
        
        print(f"✅ Vocabulary built:")
        print(f"   - Brands: {len(self.vocabulary['brands'])}")
        print(f"   - Part Types: {len(self.vocabulary['part_types'])}")
        print(f"   - Specifications: {len(self.vocabulary['specifications'])}")
        print(f"   - Common Terms: {len(self.vocabulary['common_terms'])}")
        #print(self.vocabulary['part_types'])
         
        return self.vocabulary
    
  
    
    def search_by_description(self, df, query, threshold=70):
        """
        Search items by description using NLP matching.
        
        Args:
            df: DataFrame with DESCRIPTION column
            query: Search query
            threshold: Fuzzy match threshold (60-100)
        
        Returns:
            DataFrame with matching items
        """
        if df.empty or "DESCRIPTION" not in df.columns:
            return pd.DataFrame()
        
        query_doc = self.nlp(query.lower())
        query_tokens = {token.lemma_.lower() for token in query_doc 
                       if not token.is_stop and not token.is_punct}
        
        if not query_tokens:
            # If no meaningful tokens, use fuzzy matching
            return self._fuzzy_description_search(df, query, threshold)
        
        # Score each description
        scores = []
        for idx, row in df.iterrows():
            desc = str(row.get("DESCRIPTION", ""))
            if pd.isna(desc):
                scores.append(0)
                continue
            
            desc_doc = self.nlp(desc.lower())
            desc_tokens = {token.lemma_.lower() for token in desc_doc 
                          if not token.is_stop and not token.is_punct}
            
            # Calculate similarity
            if not desc_tokens:
                scores.append(0)
                continue
            
            overlap = len(query_tokens & desc_tokens)
            similarity = (overlap / len(query_tokens)) * 100 if query_tokens else 0
            scores.append(similarity)
        
        # Add scores to dataframe
        df_copy = df.copy()
        df_copy["match_score"] = scores
        
        # Return rows above threshold, sorted by score
        results = df_copy[df_copy["match_score"] >= threshold].sort_values(
            "match_score", ascending=False
        )
        
        return results.drop("match_score", axis=1)
    
    def _fuzzy_description_search(self, df, query, threshold):
        """Fallback fuzzy search for descriptions."""
        try:
            descriptions = df["DESCRIPTION"].dropna().tolist()
            matches = process.extract(
                query,
                descriptions,
                scorer=fuzz.partial_ratio,
                limit=20
            )
            
            matching_descs = [m[0] for m in matches if m[1] >= threshold]
            return df[df["DESCRIPTION"].isin(matching_descs)]
        except:
            return pd.DataFrame()
    
    def extract_search_intent(self, query):
        """
        Extract search intent from natural language query.
        
        Args:
            query: Natural language query (e.g., "show me all bearings from SKF")
        
        Returns:
            Dict with extracted info: {brand, part_type, specifications}
        """
        doc = self.nlp(query)
        
        intent = {
            "brands": [],
            "part_types": [],
            "specifications": [],
            "numbers": []
        }
        
        # Extract entities
        for ent in doc.ents:
            if ent.label_ == "ORG":
                intent["brands"].append(ent.text.upper())
            elif ent.label_ in ["PRODUCT", "WORK_OF_ART"]:
                intent["part_types"].append(ent.text.upper())
        
        # Extract nouns (potential part types)
        for token in doc:
            if token.pos_ in ["NOUN", "PROPN"]:
                # Check if it's in our vocabulary
                if token.text.upper() in self.vocabulary["part_types"]:
                    intent["part_types"].append(token.text.upper())
            
            # Extract numbers
            if token.like_num or token.is_digit:
                intent["numbers"].append(token.text)
        
        return intent


# Global instance
_vocab_builder = None

def get_vocab_builder():
    """Get or create singleton vocabulary builder."""
    global _vocab_builder
    if _vocab_builder is None:
        logging.info("Started : Vocabolary Building")
        _vocab_builder = VocabularyBuilder()
        logging.info("End : Vocabolary Creation")
    return _vocab_builder