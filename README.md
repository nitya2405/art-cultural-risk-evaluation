# Art & Cultural Risk Evaluation System  
**Visual Similarity with Confidence-Aware Risk Scoring**

---

## Overview

Global brands, designers, and institutions increasingly rely on visual inspiration drawn from historical and cultural artifacts. However, visual similarity alone can be misleading when cultural attribution is weak or incomplete. Misinterpreting resemblance as cultural equivalence can lead to reputational, ethical, and compliance risks.

This project presents a **risk-aware decision-support system** that evaluates visual similarity between cultural artifacts while explicitly accounting for **metadata uncertainty**. Rather than predicting culture or ownership, the system estimates **how cautiously visual resemblance should be interpreted**.

The system is intentionally conservative and explainable, reflecting how real-world risk and consulting analytics operate.

---

## Problem Statement

Visual similarity systems are often treated as objective signals, despite relying on datasets where cultural metadata is incomplete or ambiguous.

Key challenges addressed:
- Museum and archival datasets often lack strong cultural attribution
- Visual similarity does not imply cultural equivalence
- Overconfidence in weak signals can cause reputational harm
- Most ML pipelines do not model uncertainty explicitly

**Goal:**  
Design a system that separates **visual resemblance** from **cultural certainty**, and down-weights similarity scores when reference data confidence is low.

---

## Core Design Principles

- **Conservative by default**  
  Weak metadata leads to weaker conclusions.

- **Explainable at every step**  
  No black-box predictions or hidden assumptions.

- **Decision-support, not automation**  
  The system informs human judgment rather than replacing it.

- **Ethical data sourcing**  
  All reference data comes from open-access museum collections.

---

## Dataset

### Source  
- The Metropolitan Museum of Art — Open Access Collection (CC0)

### Data Characteristics
- High-quality images of textile and design artifacts
- Incomplete and uneven cultural metadata
- Fields include:
  - title
  - medium
  - object_date
  - period (often missing)
  - culture / region (frequently missing)

This dataset reflects **real-world archival uncertainty**, making it ideal for risk-focused analysis.

---

## System Architecture

Museum Images + Metadata
↓
Metadata Cleaning & Structuring
↓
Confidence Assignment (Low / Medium / High)
↓
Visual Embedding Extraction (CNN)
↓
Visual Similarity Computation
↓
Confidence-Weighted Risk Scoring
↓
Explainable Risk Signal


---

## Confidence Modeling

Artifacts are assigned confidence levels based on metadata completeness.

### Confidence Definitions

- **Low Confidence**
  - Only weak temporal information (`object_date`)
  - No culture, region, period, or dynasty

- **Medium / High Confidence**
  - Reserved for artifacts with strong cultural or historical attribution  
  - Rare by design in this dataset

Most artifacts fall under **low confidence**, which is treated as an informative outcome.

---

## Visual Representation

- Pretrained **ResNet-50** used as a fixed feature extractor  
- Each image converted into a **2048-dimensional embedding**  
- No fine-tuning or training  
- Embeddings represent visual structure, not semantic meaning  

---

## Visual Similarity

- **Cosine similarity** between embeddings  
- Range: `0 → 1`  
- Higher values indicate stronger visual resemblance  

Visual similarity is treated strictly as a **perceptual signal**.

---

## Risk-Aware Similarity Scoring

Similarity scores are weighted by metadata confidence.

### Confidence Weights

| Confidence Level | Weight |
|------------------|--------|
| High             | 1.0    |
| Medium           | 0.6    |
| Low              | 0.3    |

### Formula

Risk-Aware Similarity = Visual Similarity × Confidence Weight


---

## Example Output

389910 vs 712099 | visual=0.588 | confidence_weight=0.3 | risk_score=0.176

389910 vs 712104 | visual=0.421 | confidence_weight=0.3 | risk_score=0.126

712099 vs 712104 | visual=0.553 | confidence_weight=0.3 | risk_score=0.166


Interpretation:
- Visual resemblance exists
- Cultural certainty is low
- Final risk signal remains conservative

---

## What This System Does Not Do

- Does not classify cultural origin  
- Does not infer ownership or intent  
- Does not automate compliance decisions  
- Does not treat similarity as proof  

---

## Use Cases

- Brand and design risk assessment  
- Cultural due-diligence for campaigns  
- Ethical review of visual inspiration  
- Consulting analytics for global expansion  
- ESG and DEI advisory workflows  

---

## Tech Stack

- Python 3.11  
- PyTorch / Torchvision  
- Pandas / NumPy  
- Pillow  
- Pretrained ResNet-50  
- Cosine similarity  

---

## Why This Project Is Different

- Uncertainty is modeled explicitly  
- Logic is conservative and defensible  
- Ethical, museum-grade data sourcing  
- Clear separation of perception and interpretation  
- Consulting-grade framing  

---

## Limitations & Future Work

- Extend to contemporary brand imagery  
- Introduce expert-driven confidence overrides  
- Temporal clustering of visual styles  
- Integrate curatorial text analysis  
- Build an analyst-facing dashboard  

---

## Final Note

This system is designed to support **responsible human judgment**.  
Its strength lies in knowing **when not to overclaim**.

That restraint is intentional.
