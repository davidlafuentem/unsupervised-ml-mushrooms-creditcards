"""Diagnóstico interno de Random Forest; no recibe ni consulta el conjunto de test."""

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline


def diagnose_random_forest(features, target, preprocessor, settings, n_splits=5, seed=42):
    """Ajustar preparación en cada ronda y comparar aprendizaje/validación.

    El llamante debe pasar exclusivamente el entrenamiento reservado para desarrollo.
    Las configuraciones proceden del notebook y no se seleccionan con este diagnóstico.
    El control negativo único no es un contraste estadístico de permutaciones.
    """
    if not isinstance(features, pd.DataFrame) or features.empty:
        raise ValueError('Se requieren atributos de entrenamiento no vacíos')
    if features.columns.has_duplicates or 'class' in features.columns:
        raise ValueError('No se admiten columnas repetidas ni la etiqueta class como atributo')
    if not isinstance(target, pd.Series) or not features.index.equals(target.index):
        raise ValueError('Los atributos y etiquetas deben conservar los mismos índices')
    if not features.index.is_unique:
        raise ValueError('Los índices deben ser únicos para registrar predicciones por fila')
    if target.isna().any() or set(target) != {'e', 'p'}:
        raise ValueError('Se requieren las categorías e y p sin ausentes')
    if not isinstance(n_splits, int) or n_splits < 2 or target.value_counts().min() < n_splits:
        raise ValueError('Cada categoría necesita al menos una fila por división')
    folds = list(StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
                 .split(features, target))
    template = Pipeline([
        ('prepare', clone(preprocessor)),
        ('forest', RandomForestClassifier(**settings)),
    ])
    fingerprints = pd.util.hash_pandas_object(features, index=False)
    out_of_fold = pd.Series(index=target.index, dtype='object', name='categoria_predicha')
    assignments = pd.Series(0, index=target.index, dtype='int64')
    rows = []
    for number, (fit_pos, validation_pos) in enumerate(folds, start=1):
        fit_x, val_x = features.iloc[fit_pos], features.iloc[validation_pos]
        fit_y, val_y = target.iloc[fit_pos], target.iloc[validation_pos]
        # clone descarta todo aprendizaje previo, también el del preprocesado.
        model = clone(template).fit(fit_x, fit_y)
        fit_prediction, val_prediction = model.predict(fit_x), model.predict(val_x)
        out_of_fold.loc[val_y.index] = val_prediction
        assignments.loc[val_y.index] += 1
        rows.append({
            'division': number,
            'filas_aprendizaje': len(fit_x), 'filas_validacion': len(val_x),
            'exactitud_aprendizaje_pct': accuracy_score(fit_y, fit_prediction) * 100,
            'exactitud_validacion_pct': accuracy_score(val_y, val_prediction) * 100,
            'precision_venenosas_pct': precision_score(val_y, val_prediction, pos_label='p', zero_division=0) * 100,
            'recall_venenosas_pct': recall_score(val_y, val_prediction, pos_label='p', zero_division=0) * 100,
            'venenosas_como_comestibles': int(((val_y == 'p') & (val_prediction == 'e')).sum()),
            'comestibles_como_venenosas': int(((val_y == 'e') & (val_prediction == 'p')).sum()),
            'duplicados_exactos_cruzados': int(fingerprints.iloc[validation_pos]
                                              .isin(fingerprints.iloc[fit_pos]).sum()),
        })
    assert assignments.eq(1).all() and out_of_fold.notna().all()
    fold_results = pd.DataFrame(rows)
    fold_results['brecha_aprendizaje_validacion_pp'] = (
        fold_results['exactitud_aprendizaje_pct'] - fold_results['exactitud_validacion_pct'])
    classification = pd.DataFrame([
        {'categoria_real': category,
         'precision_porcentaje': precision_score(target, out_of_fold, pos_label=category, zero_division=0) * 100,
         'recall_porcentaje': recall_score(target, out_of_fold, pos_label=category, zero_division=0) * 100,
         'filas_reales': int(target.eq(category).sum())}
        for category in ['e', 'p']
    ]).set_index('categoria_real')
    confusion = pd.DataFrame(
        confusion_matrix(target, out_of_fold, labels=['e', 'p']),
        index=['Real: comestible (e)', 'Real: venenosa (p)'],
        columns=['Predicha: comestible (e)', 'Predicha: venenosa (p)'])
    fit_pos, validation_pos = folds[0]
    fit_y, val_y = target.iloc[fit_pos], target.iloc[validation_pos]
    shuffled = pd.Series(np.random.default_rng(seed).permutation(fit_y.to_numpy()), index=fit_y.index)
    negative_model = clone(template).fit(features.iloc[fit_pos], shuffled)
    negative_prediction = negative_model.predict(features.iloc[validation_pos])
    majority_label = fit_y.value_counts().idxmax()
    control = pd.Series({
        'exactitud_etiquetas_desordenadas_pct': accuracy_score(val_y, negative_prediction) * 100,
        'referencia_clase_mayoritaria_aprendizaje_pct': val_y.eq(majority_label).mean() * 100,
        'filas_validacion_control': len(val_y),
    })
    return {
        'folds': fold_results, 'predictions': out_of_fold, 'assignments': assignments,
        'classification': classification, 'confusion': confusion, 'negative_control': control,
        'accuracy_percent': accuracy_score(target, out_of_fold) * 100,
        'exact_duplicates': int(features.duplicated().sum()),
        'target_identical_columns': [col for col in features if features[col].equals(target)],
    }
