# Medical Report Analyzer (Academic HealthTech Project)

**⚠️ DISCLAIMER: RESEARCH & DEMONSTRATION ONLY**
This project is an academic demonstration of Natural Language Processing (NLP) techniques applied to medical text. It is **NOT** a diagnostic tool and should **NOT** be used for clinical decision-making. No medical advice is provided. All extracted information must be verified by a qualified healthcare professional.

## Project Overview
This tool analyzes unstructured medical text (e.g., medical transcriptions, clinical notes) to:
1.  **Classify** the type of report (Cardiology, Orthopedic, etc.).
2.  **Extract Key Entities** (Named Entity Recognition) such as diseases, symptoms, and vital signs.
3.  **Assess Urgency** using rule-based heuristics (detecting high fevers, critical keywords).
4.  **Detect Abnormalities** based on keyword matching and vital sign thresholds.
5.  **Generate a Patient-Friendly Summary** (simplified explanation).

The application features a modern **Dark Mode 3D UI** with interactive cards and visualizations.

## Features
- **Input**: Paste text or upload PDF reports.
- **Visual Dashboard**: 3D interactive cards, entity tags, and confidence charts.
- **Classification**: Uses TF-IDF + Logistic Regression trained on medical transcriptions.
- **NLP**: Powered by spaCy and Regex for precise entity and temperature extraction.
- **Safety**: Robust disclaimers and privacy features (hides Patient/Doctor names).

## Dataset
This project uses a hybrid data approach:
1.  **Kaggle Medical Transcriptions**: Supports `mtsamples.csv` if present.
    [https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions](https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions)
2.  **Synthetic Data Generator**: Includes a built-in script (`src/create_demo_data.py`) that generates 1000+ realistic medical reports across 10 specialties for out-of-the-box functionality.

**Setup Data**:
Run the generator to create the training data:
```bash
python src/create_demo_data.py
```

## Installation

1.  **Clone the repository** (or unzip the project folder).
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Download spaCy model**:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The web interface will open in your default browser at `http://localhost:8501`.

## File Structure

```
medical_report_analyzer/
├── app.py                 # Main Streamlit application (UI & Logic)
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Git ignore file
├── data/                  # Directory for storing datasets and models
│   ├── demo_medical_data.csv
│   └── model.pkl
└── src/
    ├── __init__.py
    ├── create_demo_data.py # Synthetic dataset generator
    ├── nlp_utils.py       # Text cleaning, NER, urgency logic, temperature parsing
    ├── pdf_parser.py      # PDF text extraction
    └── models.py          # TF-IDF + Logistic Regression Training & Inference
```

## Ethical Considerations & Limitations
- **Bias**: The classification model is trained on a specific dataset (mtsamples) and may not generalize to other medical record formats.
- **Errors**: Rule-based logic (urgency/abnormality) is rigid and may miss nuance or context (e.g., "patient denies chest pain" might be flagged as High Urgency due to keyword "chest pain" if negation handling is imperfect). *We use basic logic for demonstration.*
- **Privacy**: No data is stored permanently. Uploaded files are processed in-memory or temporarily.

## Tech Stack
- **Python 3.8+**
- **Streamlit**: Web Interface
- **spaCy**: Named Entity Recognition
- **scikit-learn**: Machine Learning (Classification)
- **pandas/numpy**: Data Manipulation
- **pdfplumber**: PDF Parsing

---
*Created for Academic Demonstration Purposes.*
