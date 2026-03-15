# Clinical Decision Rule for Asthma Follow-Up Reminder

## Introduction

This project simulates the development and implementation of a Clinical Decision Support (CDS) rule in OpenEMR using a locally run Large Language Model (LLM). The CDS rule targets asthma management in patients aged 5 years and older, in accordance with the NAEPP EPR-3 guidelines. The goal is to ensure that asthma control assessments are conducted within the appropriate clinical intervals, thereby improving long-term management, treatment adjustments, and patient outcomes. This assignment demonstrates skills in prompt engineering, Python-based LLM integration, rule authoring in OpenEMR, and evaluation of LLM generated clinical logic.

## Prompt Engineering and Iteration

### Original Prompts

**System Prompt**
You are a Clinical Decision Support System (CDSS). Your job is to generate structured clinical reminders for healthcare providers based on current asthma management guidelines.
The reminders should:
- Follow the NAEPP EPR-3 guidelines
- Include appropriate follow-up intervals
- Support evidence-based care

**User Prompt** 

Asthma Follow-Up Reminder
Create a clinical reminder for patients aged 5 years and older diagnosed with asthma who have not had a documented asthma control assessment within the recommended follow-up intervals.

The reminder should:

- Trigger during any clinical encounter or scheduled follow-up visit  
- Apply to patients diagnosed with asthma 
- Prompt clinicians to:  
  - Assess asthma control based on impairment and risk  
  - Evaluate inhaler technique, medication adherence, and side effects  
  - Review and update the written asthma action plan  
  - Adjust therapy using the stepwise approach from the NAEPP EPR-3 guidelines  
  - Schedule appropriate follow-up based on NAEPP EPR-3 recommendations asthma control, proper medication technique, written asthma action plan, patient adherence, patient concerns.  

### Revised Prompts

**System Prompt (system_prompt.md):**

You are a Clinical Decision Support System (CDSS). Your job is to generate accurate, concise, and actionable clinical reminders that follow clinical evidence-based guidelines. For asthma care, use the NAEPP EPR-3 guidelines. Format reminders clearly for clinician use within an EHR interface. Support decisions related to assessment, monitoring, therapy adjustment, and follow-up.

**User Prompt (user_prompt.md):**

You are a Clinical Decision Support (CDS) Assistant. Create an evidence-based clinical reminder for patients aged 5 years and older with an active asthma diagnosis who have not received an asthma control assessment within the recommended follow-up interval, in accordance with the NAEPP EPR-3 guidelines.

Your reminder must include:  
1. Trigger Logic 
   When should the reminder activate?  
   Example: Any clinical encounter or scheduled follow-up where no asthma control assessment has been documented within the past 1–6 months, based on the last control status.
2. Inclusion Criteria 
   - Age >= 5 years 
   - Active diagnosis of asthma
3. Clinical Prompt Details (impairment/risk domain, inhaler technique, adherence, side effects, action plan)  
4. Stepwise Treatment Approach (Steps 1–6)  
5. Follow-up Recommendation

Format the output in structured paragraphs. Do not use bullet points. Use professional clinical language suitable for EHR integration.

### Iteration and Rationale

Initial tests were performed using Mistral and Phi-3 models, but they did not produce clinically complete or structured reminders. Mistral lacked context depth and omitted follow-up logic. Phi-3 failed to structure the stepwise treatment approach. After evaluation, the prompt was re-tested using LLaMA 3 through the local Ollama interface. This model delivered the most accurate and EHR-ready output, fully aligned with NAEPP EPR-3 asthma guidelines. The model structured the output using clinical paragraphs and clearly articulated assessment domains, medication steps, and follow-up timing.

### Guidelines Referenced

- National Asthma Education and Prevention Program (NAEPP) Expert Panel Report 3 (EPR-3): Guidelines for the Diagnosis and Management of Asthma [^1].


## LLM Model Used

- **Model:** LLaMA 3
- **Interface:** Ollama (local deployment)
- **Input Format:** Prompts were stored in system_prompt.md and user_prompt.md files.
- **Output File:** The generated reminder was saved to `src/data/cdr_response.md`.

## Qualitative Evaluation of Output

- The generated output from LLaMA 3 was clinically accurate as compared to others and aligned with the expectations set in the user prompt. It adhered to the NAEPP EPR-3 guidelines by describing the necessary components for an asthma control assessment. 
- The formatting was structured into professional clinical paragraphs suitable for EHR display, as instructed. The inclusion of **stepwise treatment escalation** (from Step 1: SABA as needed to Step 6: High-dose ICS + LABA + oral corticosteroids + omalizumab if allergic) and **follow-up recommendations** (1–6 months if well controlled, 2–6 weeks if not well controlled, and 2 weeks with possible oral corticosteroids if very poorly controlled) directly fulfilled the core requirements of the prompt. 
- One key observation is that the **accuracy of the output relies heavily on how precise and detailed the prompt is**. Since LLMs can sometimes introduce variability or hallucinate when the prompt lacks specificity, it's critical to explicitly state clinical expectations like **exact medication steps**, and **recommended follow-up intervals**. This ensures consistency, especially because local or online models can generate slightly different outputs each time they are run. 
- The helpful parts of the output were its structured clinical tone. However it needs improvement focused on making the output more elaborative and detailed.

## Python Script Functionality

The Python script `main.py` is located in the `src/` directory and automates the interaction with the local LLM.

### Script Responsibilities:
- Reads the prompt content from `src/data/system_prompt.md` and `src/data/user_prompt.md`
- Sends the prompts to the LLaMA 3 model via the Ollama API using a subprocess
- Captures the model's output and writes it to `src/data/cdr_response.md`

### Sample Code Snippet:
```python
from pathlib import Path
import ollama

# Define file paths
data_dir = Path(__file__).parent / "data"
system_prompt_path = data_dir / "system_prompt.md"
user_prompt_path = data_dir / "user_prompt.md"
response_path = data_dir / "cdr_response.md"

# Load prompts
with open(system_prompt_path) as f:
    system_prompt = f.read()

with open(user_prompt_path) as f:
    user_prompt = f.read()

# Call the LLM
response = ollama.chat(
    model="llama3",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
)

# Save the response
with open(response_path, "w") as f:
    f.write(response["message"]["content"])

print("CDR response saved to:", response_path)
```

## CDR Implementation

### Title of the Rule:
**Asthma: Follow-Up Reminder**

### Inclusion/Exclusion Logic:
**Inclusion Criteria:**
- Patient age is **5 years or older**
- **Active asthma diagnosis** (ICD-10: J45.909)
- No documented asthma control assessment within the recommended **follow-up interval** (i.e., past 1–6 months depending on control status)

**Exclusion Criteria:**
- Patients under the age of 5
- Patients without an asthma diagnosis
- Patients who already received an asthma control assessment in the appropriate time frame

### Target Condition and Reminder:
The target condition is **persistent or uncontrolled asthma** in patients aged 5 years and older. The reminder prompts the clinician to perform an **asthma control assessment** including both impairment and risk domains, check **inhaler technique**, **adherence**, and **side effects**, and then adjust therapy following the **NAEPP EPR-3 stepwise approach**. The reminder also advises appropriate **follow-up intervals** based on asthma control level.

### Action Category and Item:
- **Action Category:** Clinical Reminder
- **Action Item:** Reminder - Asthma (Follow Up)

## Evidence of Rule Triggering

### Screenshots

The CDR Pop-up alert in the patient chart:

![image](src/image/Pop-up.png)

The clinical reminder rule: 

![image](src/image/Clinical_Reminder.png)

Rule Details:

![image](src/image/Rules_Detail_1.png)

![image](src/image/Rules_Detail_2.png)

### How rules were triggered

This clinical reminder was triggered in OpenEMR when a patient aged 5 or older with an active asthma diagnosis **did not have a documented asthma control assessment within the past 6 months**. The rule is designed to support follow-up care for patients with well-controlled asthma by ensuring reassessments are completed within the recommended interval.

When the patient chart was opened, the reminder appeared as a popup alert to the clinician, that a follow-up assessment was overdue.

- The patient met the inclusion criteria (age >= 5 years, Sex = Male and a diagnosis of Asthma).
- There was **no recorded asthma control assessment in the past 6 months**.
- The reminder interval was configured to 6 months based on clinical guidelines for well-controlled asthma.
- The clinical reminder appeared automatically upon accessing the patient chart.

### References

[^1]: National Heart, Lung, and Blood Institute. (2012). Asthma care quick reference: Diagnosing and managing asthma (NIH Publication No. 07-4051). U.S. Department of Health and Human Services, National Institutes of Health. https://www.nhlbi.nih.gov/files/docs/guidelines/asthma_qrg.pdf