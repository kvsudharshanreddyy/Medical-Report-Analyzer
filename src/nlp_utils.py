
import spacy
import re

# Load the small English model.
# NOTE: User needs to run `python -m spacy download en_core_web_sm`
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading language model for the spaCy POS tagger\n"
        "(don't worry, this will only happen once)")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def clean_text(text):
    """
    Simulated text cleaning.
    Removes extra whitespace, non-ascii chars, etc.
    """
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text) # Remove non-ascii
    return text.strip()

def extract_entities(text):
    """
    Extracts entities using spaCy NER.
    Returns a dictionary of entity types and their values.
    """
    entities = {}
    
    # 1. Standard SpaCy Extraction
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ not in entities:
            entities[ent.label_] = []
        if ent.text not in entities[ent.label_]:
            entities[ent.label_].append(ent.text)
            
    # 2. Custom Regex for Temperature (Vital Signs)
    # Matches: 101.2 F, 38.5 C, 99 degrees, etc.
    temp_pattern = r'\b(\d{2,3}(?:\.\d)?)\s*(?:deg|°|degrees)?\s*([FfCc])\b'
    temps = re.findall(temp_pattern, text)
    
    if temps:
        entities['VITAL_SIGN'] = entities.get('VITAL_SIGN', [])
        for t in temps:
            # t is a tuple ('101.2', 'F')
            full_temp = f"{t[0]} °{t[1].upper()}"
            if full_temp not in entities['VITAL_SIGN']:
                entities['VITAL_SIGN'].append(full_temp)
                
    # 3. Cleanup: Remove temperatures that SpaCy misclassified as DATE or CARDINAL
    # This addresses the issue where "101.2F" is seen as a Date
    for misclassified_label in ['DATE', 'CARDINAL', 'QUANTITY']:
        if misclassified_label in entities:
             # Filter out items that look like our temps
             entities[misclassified_label] = [
                 item for item in entities[misclassified_label] 
                 if not re.search(temp_pattern, item)
             ]
             # Remove key if empty
             if not entities[misclassified_label]:
                 del entities[misclassified_label]

    return entities

def assess_urgency(text):
    """
    Rule-based urgency assessment.
    Returns: 'High', 'Medium', 'Low'
    """
    text_lower = text.lower()
    
    high_keywords = [
        'critical', 'emergency', 'severe', 'acute', 'life-threatening', 
        'immediate attention', 'unstable', 'hemorrhage', 'heart attack', 'stroke'
    ]
    medium_keywords = [
        'moderate', 'follow-up', 'observation', 'discomfort', 'pain', 
        'abnormal', 'infection', 'fever'
    ]
    

    
    # Simple negation handling
    sentences = re.split(r'[.!?]', text_lower)
    
    for sent in sentences:
        words = sent.split()
        for kw in high_keywords:
            if kw in sent:
                # Check for negation in the 3 words preceding the keyword
                kw_index = sent.find(kw)
                preceding_text = sent[:kw_index].split()[-3:]
                if not any(neg in preceding_text for neg in ['no', 'not', 'denies', 'negative']):
                    return 'High'
                    
    for sent in sentences:
        words = sent.split()
        for kw in medium_keywords:
            if kw in sent:
                # Check for negation
                kw_index = sent.find(kw)
                preceding_text = sent[:kw_index].split()[-3:]
                if not any(neg in preceding_text for neg in ['no', 'not', 'denies', 'negative']):
                    return 'Medium'

    # Check for High Fever in Temperature
    # Extract temps again just for this check (or pass entities in - but to keep signature same we re-extract)
    temp_pattern = r'\b(\d{2,3}(?:\.\d)?)\s*(?:deg|°|degrees)?\s*([FfCc])\b'
    temps = re.findall(temp_pattern, text)
    for val, unit in temps:
        try:
            val_float = float(val)
            # High fever thresholds: > 103 F or > 39.4 C
            if (unit.lower() == 'f' and val_float > 103.0) or (unit.lower() == 'c' and val_float > 39.4):
                return 'High'
            # Moderate fever: > 100.4 F or > 38 C
            if (unit.lower() == 'f' and val_float > 100.4) or (unit.lower() == 'c' and val_float > 38.0):
                return 'Medium'
        except ValueError:
            pass

            
    return 'Low'

def detect_abnormality(text):
    """
    Rule-based abnormality detection.
    Returns: 'Abnormal', 'Normal' (default)
    """
    text_lower = text.lower()
    abnormal_keywords = [
        'abnormal', 'elevated', 'decreased', 'positive for', 'malignant', 
        'irregular', 'lesion', 'fracture', 'concerns for'
    ]
    
    for kw in abnormal_keywords:
        if kw in text_lower:
            return 'Abnormal'
            
    # Check for Fever
    temp_pattern = r'\b(\d{2,3}(?:\.\d)?)\s*(?:deg|°|degrees)?\s*([FfCc])\b'
    temps = re.findall(temp_pattern, text)
    for val, unit in temps:
        try:
            val_float = float(val)
            if (unit.lower() == 'f' and val_float > 100.4) or (unit.lower() == 'c' and val_float > 38.0):
                return 'Abnormal'
        except ValueError:
            pass
            
    return 'Normal'

def generate_patient_friendly_summary(text, entities):
    """
    Generates a simple summary based on extracted entities.
    This is a simplistic template-based generation, purely for demonstration.
    """
    summary_lines = []
    
    sentiment = detect_abnormality(text)
    urgency = assess_urgency(text)
    
    summary_lines.append(f"**Report Overview**: The analysis suggests this report contains findings that are considered **{sentiment}** with a **{urgency}** meaningful urgency level.")
    
    if 'DISEASE' in entities:
        diseases = ", ".join(entities['DISEASE'][:3])
        summary_lines.append(f"**Mentioned Conditions**: The report mentions: {diseases}.")
    

        
    summary_lines.append("\n*Note: This is an automated summary and not a replacement for professional medical advice.*")
    
    return "\n\n".join(summary_lines)
