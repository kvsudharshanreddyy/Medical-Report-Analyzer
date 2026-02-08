
import pandas as pd
import random

# Specialties and their keywords/templates
specialties = {
    "Allergy / Immunology": [
        "Patient presents with seasonal allergies. Prescribed Zyrtec.",
        "History of peanut allergy. Epipen refill requested.",
        "Follow-up for asthma. Wheezing noted on exam.",
        "Evaluation for allergic rhinitis. Skin prick test positive for dust mites.",
        "Consult for recurring hives. Likely idiopathic urticaria."
    ],
    "Cardiovascular / Pulmonary": [
        "Patient complains of chest pain on exertion. EKG normal.",
        "Follow-up for hypertension. BP 130/85.",
        "Shortness of breath. CXR shows mild congestion.",
        "History of atrial fibrillation. On warfarin.",
        "Heart murmur detected. Echocardiogram ordered.",
        "Status post CABG. Incision healing well.",
        "COPD exacerbation. Started on prednisone.",
        "Evaluation for palpitation. Holter monitor placed."
    ],
    "Dentistry": [
        "Extraction of wisdom tooth #32. No complications.",
        "Routine cleaning. Fluoride treatment applied.",
        "Root canal on tooth #14. Temporary crown placed.",
        "Consult for braces. Orthodontic plan discussed."
    ],
    "Dermatology": [
        "Rash on left arm. Prescribed hydrocortisone.",
        "Biopsy of mole on back. Results pending.",
        "Acne consultation. Started on isotretinoin.",
        "Wart removal using cryotherapy.",
        "Eczema flare-up. Advised moisturizing cream."
    ],
    "Gastroenterology": [
        "Colonoscopy reveals 2 polyps. Removed.",
        "GERD symptoms worsening. Increased omeprazole.",
        "Abdominal pain RLQ. Rule out appendicitis.",
        "History of Crohn's disease. Currently in remission.",
        "Upper endoscopy showed gastritis."
    ],
    "Neurology": [
        "Migraine headaches for 3 days. Sumatriptan prescribed.",
        "Numbness in fingers using carpal tunnel splint.",
        "Seizure disorder. Levels of Keppra monitored.",
        "Evaluation for memory loss. MMSE score 26/30.",
        "Parkinson's follow-up. Tremor slightly improved."
    ],
    "Orthopedic": [
        "Fracture of distal radius with cast applied.",
        "Knee pain. MRI shows meniscus tear.",
        "Back pain after heavy lifting. Physical therapy recommended.",
        "Post-op hip replacement check. Range of motion good.",
        "Shoulder rotator cuff injury. Conservative management."
    ],
    "Psychiatry / Psychology": [
        "Anxiety and panic attacks. Therapy started.",
        "Depression screening positive. SSRI initiated.",
        "Bipolar disorder. Mood stable on lithium.",
        "Evaluation for ADHD. Concerta trial started.",
        "Insomnia. Sleep hygiene education provided."
    ],
    "Radiology": [
        "MRI Brain: No acute intracranial abnormality.",
        "CT Abdomen: Normal study.",
        "X-ray Chest: No pneumonia.",
        "Ultrasound Thyroid: 2cm nodule identified.",
        "Mammogram: BI-RADS 2. Benign findings."
    ],
    "Surgery": [
        "Laparoscopic cholecystectomy. Gallbladder removed.",
        "Hernia repair. Mesh placed.",
        "Appendectomy. Appendix inflamed but not ruptured.",
        "Carotid endarterectomy. No post-op stroke.",
        "Total knee replacement. Recovering well."
    ],
    "General Medicine": [
        "Annual physical exam. Patient in good health.",
        "Follow-up for type 2 diabetes. A1C 7.2. Metformin continued.",
        "Complaint of fatigue and malaise. Sleep apnea study ordered.",
        "Obesity management. Diet and exercise plan discussed.",
        "Evaluation for hypertension. Lisinopril dosage adjusted.",
        "Patient presents with fever and chills. Flu swab negative.",
        "Routine check-up. Vaccinations updated.",
        "Discussion of smoking cessation. Nicotine patch prescribed.",
        "Thyroid panel abnormal. Levothyroxine started."
    ],
    "Urology": [
        "Patient reports urinary frequency. PSA levels elevated.",
        "Kidney stone passed naturally. Pain management with ibuprofen.",
        "Consult for BPH. Tamsulosin started.",
        "Vasectomy consultation. Procedure risks explained.",
        "Recurrent UTIs. Cystoscopy recommended."
    ],
    "Obstetrics / Gynecology": [
        "Prenatal visit at 24 weeks. Fetal heart rate normal.",
        "C-section scheduled for breech presentation.",
        "Pap smear results normal. HPV negative.",
        "Menopause symptoms. Hormone replacement therapy discussed.",
        "Pelvic pain investigation. Ultrasound reveals ovarian cyst."
    ],
    "ENT - Otolaryngology": [
        "Chronic sinusitis. CT sinuses ordered.",
        "Tonsillectomy scheduled for recurrent tonsillitis.",
        "Hearing loss in right ear. Audiogram confirms sensorineural loss.",
        "Septoplasty for deviated septum. Post-op check good.",
        "Ear infection (otitis media). Amoxicillin prescribed."
    ],
    "Neurosurgery": [
        "Lumbar laminectomy for spinal stenosis. Leg pain resolved.",
        "Craniotomy for subdural hematoma. Patient recovering in ICU.",
        "VP shunt revision. Ventricles stable on CT.",
        "Cervical fusion C5-C6. Wearing collar.",
        "Brain tumor biopsy results: Glioblastoma."
    ],
    "Hematology - Oncology": [
        "Chemotherapy cycle 3 completed. Nausea managed with Zofran.",
        "Anemia evaluation. Iron studies show low ferritin.",
        "Lymphoma staging. PET scan highlights axillary nodes.",
        "Leukemia follow-up. Bone marrow biopsy scheduled.",
        "Consult for blood clot in leg (DVT). Started on Eliquis."
    ],
    "Ophthalmology": [
        "Cataract surgery OD. Vision improved to 20/30.",
        "Glaucoma check. Intraocular pressure 18 mmHg.",
        "Macular degeneration. AREDS2 vitamins recommended.",
        "Diabetic retinopathy screening. No neovascularization.",
        "Lasik consultation. Corneal thickness adequate."
    ],
    "Nephrology": [
        "Chronic kidney disease stage 3. Avoid NSAIDs.",
        "Dialysis access planning. Fistula mapping ultrasound ordered.",
        "Proteinuria evaluation. 24-hour urine collection pending.",
        "Acute kidney injury from dehydration. Fluids administered.",
        "Nephrolithiasis. 4mm stone in ureter."
    ],
    "Pediatrics": [
        "Well-child visit 2 months. Growth chart tracking 50th percentile.",
        "Asthma exacerbation. Albuterol nebulizer given.",
        "Hand-foot-mouth disease. Supportive care advised.",
        "Evaluation for developmental delay. Referral to speech therapy.",
        "Febrile seizure. Parents reassured."
    ]
}

data = []
for specialty, valid_templates in specialties.items():
    for template in valid_templates:
        # Add significant variation to mimic real data
        variations = [
            template,
            f"Subjective: {template} Objective: Vitals stable. Assessment: {specialty} issue. Plan: Monitor.",
            f"History: {template} Past Medical History: Unremarkable. Exam: WNL.",
            f"Consult Note: {template} - Referring for further evaluation.",
            f"ED Visit: Patient arrived with complaints related to {template} Triage level 3.",
            f"Operative Report: Procedure performed for {template} EBL 50ml.",
            f"Clinic Note: Follow up for {template} Improving.",
            f"Diagnosis: {template} Treatment: Standard protocol.",
            f"Summary: {template} Discharge condition: Stable.",
            f"Chief Complaint: {template}"
        ]
        # Weighted random selection to create imbalance similar to real datasets
        # But for this demo, we'll just take all variations to maximize data
        for var in variations:
             data.append({
                "transcription": var,
                "medical_specialty": specialty
            })

# Shuffle
random.shuffle(data)

df = pd.DataFrame(data)
df.to_csv("data/demo_medical_data.csv", index=False)
print(f"Created demo dataset with {len(df)} samples.")
