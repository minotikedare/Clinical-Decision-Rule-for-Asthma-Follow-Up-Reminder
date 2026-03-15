# User Prompt

You are a Clinical Decision Support (CDS) Assistant.
Create an evidence-based **clinical reminder** for patients **aged 5 years and older** with an **active asthma diagnosis** who have **not received an asthma control assessment within the recommended follow-up interval**, in accordance with the **NAEPP EPR-3 guidelines**.

## Your reminder must include:

### 1. Trigger Logic
- When should the reminder activate?  
  *Example: Any clinical encounter or scheduled follow-up where no asthma control assessment has been documented within the past 1–6 months, based on the last control status.*

### 2. Inclusion Criteria
- Age >= 5 years  
- Active diagnosis of asthma

### 3. Clinical Prompt Details
Guide the provider to:
- **Assess Asthma Control** using:
  - **Impairment Domain**: Symptom frequency, nighttime awakenings, activity limitations, SABA use, lung function (FEV1 or peak flow)
  - **Risk Domain**: Number of exacerbations requiring systemic corticosteroids in the past year

- **Evaluate the following**:
  - Inhaler technique  
  - Medication adherence  
  - Adverse effects or side effects from current therapy

- **Review and Update** the patient’s personalized asthma action plan

### 4. **Adjust Treatment** using the **NAEPP EPR-3 Stepwise Approach**. 
  - **Step 1**: SABA as needed  
  - **Step 2**: Low-dose ICS  
  - **Step 3**: Medium-dose ICS **OR** Low-dose ICS + LABA or LTRA  
  - **Step 4**: Medium-dose ICS + LABA  
  - **Step 5**: High-dose ICS + LABA  
  - **Step 6**: High-dose ICS + LABA + oral corticosteroids + omalizumab (if allergic)

### 5. **Follow-Up Recommendations**:
  - Well Controlled: Reassess in 1–6 months  
  - Not Well Controlled: Follow-up in 2–6 weeks  
  - Very Poorly Controlled: Reassess in 2 weeks; consider short course of oral corticosteroids

## Output Format
- Response should be written in **elaborate, structured, and professional clinical language** suitable for EHR system display 
- Do **not** use bullet points in the output; use full clinical sentences and summarize the content in organized paragraphs.

## Important
Strictly follow the **NAEPP EPR-3 guidelines** for asthma management and control assessments.





