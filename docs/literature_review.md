# Literature Review

## 1. Machine Learning for EEG-Based Epilepsy Research

Electroencephalography (EEG) provides a way to study electrical activity in the brain and is widely used in epilepsy research. Machine-learning methods have been investigated for several related tasks, including seizure detection, seizure forecasting, seizure-type classification, and the characterisation of ictal and interictal activity. Although these tasks share EEG data and computational methods, they address different problems and require different evaluation strategies.

Seizure detection focuses on identifying seizure activity that is occurring in an EEG recording. Seizure forecasting instead estimates the likelihood of a future seizure within a defined prediction horizon. Seizure classification aims to distinguish between seizure categories, while EEG characterisation examines patterns and features associated with different brain states.

Recent reviews describe growing use of conventional machine learning and deep-learning architectures for these applications. However, reported performance alone does not establish whether a model will generalise to new patients or recording environments.

## 2. Dataset Variability and Reproducibility

The availability and structure of EEG datasets are important factors in computational epilepsy research. Wong et al. (2023), in *EEG datasets for seizure detection and prediction—A review*, compared publicly available datasets and identified 17 characteristics that distinguish them. Differences in recording conditions, annotation, patient populations, and dataset organisation can affect how models are trained and evaluated.

These differences create difficulties when comparing published results. A model evaluated on one dataset may not perform similarly on another, even when both datasets contain EEG recordings associated with epilepsy. Dataset selection and preprocessing therefore need to be documented carefully.

The literature suggests that reproducibility requires more than publishing a model architecture. Researchers should also report dataset characteristics, preprocessing decisions, feature-selection procedures, data partitions, and evaluation metrics.

## 3. Patient Variability and Model Generalisation

A major challenge in EEG-based machine learning is the variability between individuals. EEG patterns can differ between patients, and models trained using recordings from one group may not perform consistently on unseen individuals.

Shafiezadeh et al. (2023), in *Methodological Issues in Evaluating Machine Learning Models for EEG Seizure Prediction*, demonstrated that evaluation strategy can substantially affect reported performance. Their comparison found that more stringent leave-one-patient-out evaluation reduced the accuracy of an XGBoost model from approximately 80% to approximately 50% across two datasets. This illustrates why random data splitting may provide an overly optimistic estimate of performance when recordings from the same individual appear in both training and testing partitions.

Research has also investigated methods for addressing differences between patients. These include patient-independent learning, domain adaptation, and approaches that combine information from multiple individuals while accounting for individual variability. Shafiezadeh et al. (2024) systematically reviewed cross-patient EEG seizure-prediction approaches and identified only 21 studies using patient-independent validation, representing approximately 4% of the literature they examined.

Together, these findings indicate that generalisation across patients remains an important methodological challenge.

## 4. Evaluation and Data Leakage

Evaluation design is central to determining whether a machine-learning model has learned meaningful patterns or has exploited similarities specific to the dataset.

Data leakage can occur when information from validation or test data influences preprocessing, feature selection, model selection, or training. For example, selecting features using the entire dataset before separating training and testing data can allow information from the test set to influence the model.

Kerr et al. (2024) discuss leakage, patient-level data structure, and other evaluation concerns in their review of machine learning for seizure detection and forecasting. They emphasise the importance of clearly separating training, validation, and test data and considering whether recordings from the same patient occur across multiple partitions.

Performance metrics also require careful interpretation. Accuracy alone may be misleading when seizure and non-seizure observations are highly imbalanced. Depending on the task, sensitivity, specificity, precision, F1-score, false-alarm rate, and probability calibration may provide additional information.

## 5. Research Gap and Rationale

Existing research demonstrates that machine learning can identify patterns in EEG recordings associated with epilepsy. However, important methodological challenges remain, particularly dataset heterogeneity, patient variability, class imbalance, data leakage, and limited external validation.

A useful direction for further computational research is to examine how evaluation choices influence the apparent performance and generalisability of EEG-based models. Rather than assuming that a more complex architecture will necessarily perform better, research should establish reliable baselines and compare models under clearly defined data-partitioning strategies.

IctalGPT will initially investigate these methodological questions through reproducible computational experiments using appropriately sourced, de-identified public datasets. The project will distinguish between seizure detection, forecasting, and classification, and will avoid interpreting retrospective model performance as evidence of clinical usefulness.

**The research gap is provisional:** further examination of primary studies is required before identifying a narrower, original research question.
