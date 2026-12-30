# IctalGPT

**An independent computational research project exploring machine learning methods for epilepsy-related EEG analysis.**

IctalGPT investigates how computational methods can characterise EEG signals associated with epilepsy, evaluate patterns across time, and assess the limits of machine-learning approaches to seizure forecasting.

(Note: This project is not part of the Neural Computation and Cognition Lab (NCCL) and is an independent study)

## Research scope

The project may investigate several connected areas:

1. **EEG characterisation** — signal quality, preprocessing, and descriptive analysis of epilepsy-related EEG.
2. **Temporal pattern analysis** — examining how EEG features vary over time and across recording contexts.
3. **Seizure forecasting research** — evaluating whether preictal features provide information about future seizure risk.
4. **Model evaluation** — comparing transparent baselines and more complex models using leakage-resistant validation.
5. **Reproducibility** — documenting datasets, preprocessing choices, experiment configurations, and limitations.

The precise research question and experimental protocol will be defined after a literature review and dataset assessment.

## Scientific principles

- Treat seizure forecasting as estimation of risk over a defined prediction horizon, not exact prediction of an individual seizure.
- Keep patient identity and recording/session boundaries separate across training and evaluation wherever the dataset permits.
- Prevent temporal, subject, and preprocessing leakage.
- Report false alarm burden, sensitivity, calibration, and event-based metrics where appropriate; do not rely on accuracy alone.
- Compare against simple baselines and clearly document class imbalance.
- Report negative and inconclusive results.
- Do not interpret model outputs as clinical advice or a diagnostic result.

## Data and privacy

Only use datasets whose terms permit the intended research and whose access conditions are appropriate. Follow dataset-specific attribution, consent, privacy, and redistribution requirements. Do not commit raw patient data, identifiable information, credentials, or restricted files to this repository.

## Repository status

**Status:** Research planning.

No model performance or clinical utility is claimed. Methods, datasets, and results will be documented as the work develops.

## Planned structure

```text
IctalGPT/
├── README.md
├── CITATION.cff
├── LICENSE
├── requirements.txt
├── data/
│   └── README.md
├── docs/
│   ├── research_question.md
│   ├── literature_review.md
│   ├── methodology.md
│   └── ethics.md
├── src/
│   ├── preprocessing/
│   ├── features/
│   ├── models/
│   └── evaluation/
├── experiments/
├── tests/
└── results/
```

## Disclaimer

IctalGPT is an educational and computational research project. It is not a medical device, does not provide medical advice, and is not intended for diagnosis, treatment, or clinical decision-making.
