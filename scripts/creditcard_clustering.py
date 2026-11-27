"""Desarrollo de clustering y comprobación final separada de la referencia fija."""

import hashlib
import pickle
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.cluster import AgglomerativeClustering, DBSCAN, KMeans
from sklearn.mixture import GaussianMixture
from sklearn.manifold import TSNE
from sklearn.neighbors import NearestNeighbors
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import FunctionTransformer
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score,
                             silhouette_score)
from threadpoolctl import threadpool_limits


LOG_AMOUNT_COLUMNS = (
    'BALANCE', 'PURCHASES', 'ONEOFF_PURCHASES', 'INSTALLMENTS_PURCHASES',
    'CASH_ADVANCE', 'CREDIT_LIMIT', 'PAYMENTS', 'MINIMUM_PAYMENTS',
)

# Identidad de la referencia educativa elegida antes de consultar test.
FINAL_REFERENCE_SPEC = {
    'preparacion': 'mediana_log_importes_standardscaler',
    'atributos': 17, 'componentes_pca_conservadas': 7,
    'grupos': 3, 'n_init': 20, 'random_state': 42, 'filas_entrenamiento': 6265,
}


def fitted_reference_digest(preprocessor, pca, model):
    """Huella de los objetos ajustados, solo en memoria; no escribe artefactos."""
    return hashlib.sha256(pickle.dumps((preprocessor, pca, model), protocol=5)).hexdigest()


def evaluate_fixed_reference(raw_features, preprocessor, pca, model):
    """Aplica la referencia elegida sin fit ni selección de configuración.

    Recibe una única partición. El llamador identifica su procedencia y garantiza
    que no intervino en el ajuste; la función no compara candidatos ni usa etiquetas.
    """
    spec = FINAL_REFERENCE_SPEC
    assert list(preprocessor.named_steps) == ['imputer', 'log_importes', 'scaler']
    assert preprocessor.named_steps['imputer'].strategy == 'median'
    assert preprocessor.named_steps['scaler'].n_samples_seen_ == spec['filas_entrenamiento']
    assert list(raw_features.columns) == list(preprocessor.feature_names_in_)
    assert len(raw_features.columns) == spec['atributos']
    assert pca.n_samples_ == spec['filas_entrenamiento'] and pca.svd_solver == 'full'
    assert pca.n_features_in_ == spec['atributos']
    assert model.n_features_in_ == spec['componentes_pca_conservadas']
    assert model.n_clusters == spec['grupos'] and model.n_init == spec['n_init']
    assert model.random_state == spec['random_state']
    positions = [raw_features.columns.get_loc(col) for col in LOG_AMOUNT_COLUMNS]
    assert preprocessor.named_steps['log_importes'].kw_args['positions'] == positions
    before = fitted_reference_digest(preprocessor, pca, model)
    with threadpool_limits(limits=1):
        prepared = pd.DataFrame(preprocessor.transform(raw_features), index=raw_features.index,
                                columns=raw_features.columns)
        projected = pd.DataFrame(pca.transform(prepared), index=raw_features.index,
                                 columns=[f'PC{i + 1}' for i in range(pca.n_components_)])
        projected = projected.iloc[:, :spec['componentes_pca_conservadas']]
        labels = pd.Series(model.predict(projected), index=raw_features.index, name='grupo')
        squared_distances = pd.Series(np.square(model.transform(projected).min(axis=1)),
                                      index=raw_features.index, name='distancia_cuadrada_centro')
        counts = labels.value_counts().sort_index()
        valid = 1 < len(counts) < len(labels)
        metrics = pd.Series({
            'filas': len(labels), 'grupos_presentes': len(counts),
            'silhouette': silhouette_score(projected, labels) if valid else np.nan,
            'davies_bouldin': davies_bouldin_score(projected, labels) if valid else np.nan,
            'calinski_harabasz': calinski_harabasz_score(projected, labels) if valid else np.nan,
            'distancia_cuadrada_media': squared_distances.mean(),
        })
    after = fitted_reference_digest(preprocessor, pca, model)
    assert before == after, 'La evaluación no puede alterar objetos ajustados.'
    return {'prepared': prepared, 'projected': projected, 'labels': labels,
            'squared_distances': squared_distances, 'metrics': metrics,
            'digest_before': before, 'digest_after': after}


def log_amounts(values, positions):
    """Comprime solo importes no negativos; no recorta ni modifica la entrada."""
    result = np.array(values, dtype=float, copy=True)
    if not np.isfinite(result).all() or (result[:, positions] < 0).any():
        raise ValueError('log1p de importes requiere datos imputados, finitos y no negativos.')
    result[:, positions] = np.log1p(result[:, positions])
    return result


def compare_kmeans(spaces, k_values=range(2, 13), sample_size=1500, seed=42):
    """Misma muestra de filas para silhouette; otras métricas sobre todas las filas.

    Conserva los modelos para inspeccionarlos sin volver a ajustarlos.
    No selecciona una representación ni evalúa validación/test.
    """
    reference = next(iter(spaces.values())).index
    assert all(frame.index.equals(reference) for frame in spaces.values())
    positions = np.random.default_rng(seed).choice(
        len(reference), size=min(sample_size, len(reference)), replace=False)
    rows, models = [], {}
    with threadpool_limits(limits=1):
        for name, frame in spaces.items():
            for k in k_values:
                model = KMeans(n_clusters=k, n_init=20, random_state=seed)
                labels = model.fit_predict(frame)
                counts = np.bincount(labels, minlength=k)
                sampled_labels = labels[positions]
                groups = np.unique(sampled_labels).size
                silhouette = (silhouette_score(frame.iloc[positions], sampled_labels)
                              if 1 < groups < len(positions) else np.nan)
                rows.append({
                    'representacion': name, 'k': k,
                    'inercia_por_fila': model.inertia_ / len(frame),
                    'silhouette_muestra': silhouette,
                    'davies_bouldin': davies_bouldin_score(frame, labels),
                    'calinski_harabasz': calinski_harabasz_score(frame, labels),
                    'grupo_menor_filas': counts.min(),
                    'grupo_mayor_filas': counts.max(),
                    'grupos_en_muestra': groups,
                    'iteraciones': model.n_iter_,
                })
                models[name, k] = model
    return pd.DataFrame(rows), models, reference.take(positions)


def validate_stability(raw_train, raw_validation, preprocessor, pca, models,
                       train_spaces, validation_spaces, candidates,
                       seeds=(7, 21, 42), fraction=0.80, pca_space_name='pca_80'):
    """Semillas con preparación fija; remuestras sin reemplazo con reajuste completo.

    Cada ARI compara predicciones sobre las mismas filas de validación contra el
    modelo base de semilla 42 y entrenamiento completo, dentro de cada espacio.
    El número de componentes y k se mantienen fijos; no selecciona un modelo final.
    """
    assert raw_train.index.is_unique and raw_validation.index.is_unique
    assert set(raw_train.index).isdisjoint(raw_validation.index)
    rows, runs = [], {}
    n_subset = int(len(raw_train) * fraction)
    with threadpool_limits(limits=1):
        for name, k in candidates.items():
            baseline = models[name, k]
            base_labels = baseline.predict(validation_spaces[name])
            for mode, seed in [('base', 42)] + [('semilla', s) for s in seeds if s != 42] + [
                    ('remuestra', s) for s in seeds]:
                prep, projection = preprocessor, pca if name == pca_space_name else None
                indices = raw_train.index
                if mode == 'base':
                    model, validation = baseline, validation_spaces[name]
                elif mode == 'semilla':
                    model = clone(baseline).set_params(random_state=seed)
                    model.fit(train_spaces[name])
                    validation = validation_spaces[name]
                else:
                    positions = np.random.default_rng(seed).choice(
                        len(raw_train), n_subset, replace=False)
                    subset = raw_train.iloc[positions]
                    indices = subset.index
                    prep = clone(preprocessor)
                    prepared = prep.fit_transform(subset)
                    validation = prep.transform(raw_validation)
                    if projection is not None:
                        projection = clone(pca).set_params(n_components=train_spaces[name].shape[1])
                        prepared = projection.fit_transform(prepared)
                        validation = projection.transform(validation)
                    # Misma inicialización: cambia la muestra y todo su preprocesado,
                    # no además la semilla de K-Means.
                    model = clone(baseline).set_params(random_state=42)
                    model.fit(prepared)
                labels = model.predict(validation)
                counts = np.bincount(labels, minlength=k)
                groups = np.unique(labels).size
                enough_groups = 1 < groups < len(labels)
                distances = model.transform(validation)
                rows.append({
                    'representacion': name, 'k': k, 'prueba': mode, 'semilla': seed,
                    'filas_ajuste': len(indices),
                    'ari_validacion_vs_base': adjusted_rand_score(base_labels, labels),
                    'silhouette_validacion': (silhouette_score(validation, labels)
                                              if enough_groups else np.nan),
                    'davies_bouldin_validacion': (davies_bouldin_score(validation, labels)
                                                if enough_groups else np.nan),
                    'calinski_harabasz_validacion': (calinski_harabasz_score(validation, labels)
                                                   if enough_groups else np.nan),
                    'distancia_cuadrada_media_validacion': np.square(distances.min(axis=1)).mean(),
                    'distancia_cuadrada_media_ajuste': model.inertia_ / len(indices),
                    'grupo_menor_validacion': counts.min(),
                    'grupo_mayor_validacion': counts.max(),
                    'iteraciones': model.n_iter_,
                })
                runs[name, mode, seed] = {
                    'model': model, 'preprocessor': prep, 'pca': projection,
                    'fit_indices': indices,
                    'validation_labels': pd.Series(labels, index=raw_validation.index),
                }
    return pd.DataFrame(rows), runs


def fit_log_reference(raw_train, raw_validation, preprocessor, pca, kmeans_models,
                      n_components):
    """Una alternativa: mediana → log1p en ocho importes → escalado; solo train.

    Clona la definición original de preparación/PCA/K-Means. La cantidad PCA es
    fija para aislar el cambio de preparación, no se vuelve a buscar un umbral.
    """
    assert raw_train.columns.equals(raw_validation.columns)
    assert set(raw_train.index).isdisjoint(raw_validation.index)
    alternative = clone(preprocessor)
    assert list(alternative.named_steps) == ['imputer', 'scaler']
    positions = [raw_train.columns.get_loc(col) for col in LOG_AMOUNT_COLUMNS]
    alternative.steps.insert(1, ('log_importes', FunctionTransformer(
        log_amounts, kw_args={'positions': positions}, feature_names_out='one-to-one')))
    alternative.fit(raw_train)
    train = pd.DataFrame(alternative.transform(raw_train), index=raw_train.index,
                         columns=raw_train.columns)
    validation = pd.DataFrame(alternative.transform(raw_validation), index=raw_validation.index,
                              columns=raw_validation.columns)
    projection = clone(pca)
    train_pca = pd.DataFrame(projection.fit_transform(train), index=train.index,
                             columns=[f'PC{i + 1}' for i in range(train.shape[1])])
    validation_pca = pd.DataFrame(projection.transform(validation), index=validation.index,
                                  columns=train_pca.columns)
    train_spaces = {'atributos_17': train, 'pca_7': train_pca.iloc[:, :n_components]}
    validation_spaces = {'atributos_17': validation, 'pca_7': validation_pca.iloc[:, :n_components]}
    models = {}
    with threadpool_limits(limits=1):
        for name, original_name in [('atributos_17', 'atributos_17'), ('pca_7', 'pca_80')]:
            model = clone(kmeans_models[original_name, 3])
            model.fit(train_spaces[name])
            models[name, 3] = model
    return alternative, projection, train_spaces, validation_spaces, models


def summarize_log_comparison(base_stability, base_runs, log_stability, log_runs,
                              common_validation):
    """Estabilidad respecto a cada base propia y geometría en una referencia común."""
    rows = []
    with threadpool_limits(limits=1):
        for preparation, table, runs in [('original', base_stability, base_runs),
                                          ('log_importes', log_stability, log_runs)]:
            for name in table['representacion'].unique():
                data = table[table['representacion'] == name]
                resamples = data.loc[data['prueba'] == 'remuestra', 'ari_validacion_vs_base']
                seeds = data.loc[data['prueba'] == 'semilla', 'ari_validacion_vs_base']
                base = data.loc[data['prueba'] == 'base'].iloc[0]
                labels = runs[name, 'base', 42]['validation_labels']
                assert labels.index.equals(common_validation.index)
                rows.append({
                    'preparacion': preparation,
                    'representacion': '17_atributos' if name == 'atributos_17' else '7_componentes',
                    'ari_minimo_remuestras': resamples.min(),
                    'ari_mediano_remuestras': resamples.median(),
                    'ari_minimo_semillas': seeds.min(),
                    'silhouette_validacion_propia': base['silhouette_validacion'],
                    'silhouette_validacion_17_original': silhouette_score(common_validation, labels),
                    'grupo_menor_validacion': base['grupo_menor_validacion'],
                    'grupo_mayor_validacion': base['grupo_mayor_validacion'],
                })
    return pd.DataFrame(rows)


def compare_dbscan(spaces, sample_size=2000, seed=42, min_samples=10,
                   percentiles=(50, 75, 90)):
    """DBSCAN en la misma muestra por espacio; métricas excluyen ruido.

    Radios de la distancia al décimo punto contando el propio punto, sin etiquetas.
    La preparación ya está ajustada en entrenamiento completo. No ofrece predict.
    """
    reference = next(iter(spaces.values())).index
    assert all(frame.index.equals(reference) for frame in spaces.values())
    positions = np.random.default_rng(seed).choice(
        len(reference), min(sample_size, len(reference)), replace=False)
    indices = reference.take(positions)
    rows, models, neighbor_distances = [], {}, {}
    with threadpool_limits(limits=1):
        for name, frame in spaces.items():
            sample = frame.loc[indices]
            neighbors = NearestNeighbors(n_neighbors=min_samples, metric='euclidean').fit(sample)
            distances = neighbors.kneighbors(sample, return_distance=True)[0][:, -1]
            neighbor_distances[name] = pd.Series(distances, index=indices)
            for percentile in percentiles:
                radius = float(np.percentile(distances, percentile))
                model = DBSCAN(eps=radius, min_samples=min_samples, metric='euclidean').fit(sample)
                models[name, percentile] = model
                labels = model.labels_
                mask = labels != -1
                retained = sample.loc[mask]
                retained_labels = labels[mask]
                counts = pd.Series(retained_labels).value_counts()
                groups = len(counts)
                valid = 1 < groups < mask.sum()
                rows.append({
                    'representacion': name, 'percentil_radio': percentile, 'radio': radius,
                    'filas_muestra': len(sample), 'grupos': groups,
                    'ruido_filas': (~mask).sum(), 'cobertura_porcentaje': mask.mean() * 100,
                    'nucleos_filas': len(model.core_sample_indices_),
                    'borde_filas': mask.sum() - len(model.core_sample_indices_),
                    'grupo_menor': counts.min() if groups else 0,
                    'grupo_mayor': counts.max() if groups else 0,
                    'silhouette_sin_ruido': silhouette_score(retained, retained_labels) if valid else np.nan,
                    'davies_bouldin_sin_ruido': davies_bouldin_score(retained, retained_labels) if valid else np.nan,
                    'calinski_harabasz_sin_ruido': calinski_harabasz_score(retained, retained_labels) if valid else np.nan,
                })
    return pd.DataFrame(rows), models, indices, neighbor_distances


def project_tsne(prepared_sample):
    """Mapa exploratorio de una muestra preparada; sin etiquetas ni test."""
    model = TSNE(n_components=2, perplexity=30, init='pca', learning_rate='auto',
                 max_iter=1000, random_state=42, n_jobs=1)
    with threadpool_limits(limits=1):
        values = model.fit_transform(prepared_sample)
    return pd.DataFrame(values, index=prepared_sample.index,
                        columns=['tSNE1', 'tSNE2']), model


def profile_means(raw_features, labels):
    """Medias y recuentos observados para describir, no para ajustar un modelo."""
    assert raw_features.index.equals(labels.index)
    grouped = raw_features.groupby(labels.rename('grupo'))
    return grouped.mean(), grouped.count()


def describe_patterns(raw_features, labels):
    """Distribución descriptiva por grupo; sin ajustar modelos ni inferir necesidades.

    Los porcentajes por atributo excluyen ausentes y muestran su denominador.
    El intervalo P25–P75 abarca la mitad central de valores observados.
    """
    assert raw_features.index.equals(labels.index)
    rows = []
    for group, frame in raw_features.groupby(labels.rename('grupo')):
        for column in raw_features.columns:
            observed = frame[column].dropna()
            rows.append({
                'grupo': group, 'atributo': column, 'clientes_grupo': len(frame),
                'observados': len(observed), 'ausentes': frame[column].isna().sum(),
                'p25': observed.quantile(0.25), 'mediana': observed.median(),
                'p75': observed.quantile(0.75),
                'porcentaje_cero_observados': observed.eq(0).mean() * 100,
                'porcentaje_positivo_observados': observed.gt(0).mean() * 100,
            })
    return pd.DataFrame(rows)


def detect_unusual(train, validation):
    """Rareza exploratoria con umbral aprendido solo en entrenamiento; sin test."""
    assert train.index.is_unique and validation.index.is_unique
    assert set(train.index).isdisjoint(validation.index)
    assert train.columns.equals(validation.columns)
    model = IsolationForest(n_estimators=200, max_samples=256, contamination=0.02,
                            random_state=42, n_jobs=1)
    with threadpool_limits(limits=1):
        model.fit(train)
        results = {}
        for partition, frame in [('entrenamiento', train), ('validacion', validation)]:
            results[partition] = pd.DataFrame({
                'score_samples': model.score_samples(frame),
                'decision_function': model.decision_function(frame),
                'senal': model.predict(frame),
            }, index=frame.index)
    return model, results


def compare_algorithms(spaces, validation_spaces, kmeans_models, candidates,
                       silhouette_indices):
    """Ward y GMM con el mismo k candidato, sin optimización equivalente ni test."""
    rows, validation_rows, models = [], [], {}
    with threadpool_limits(limits=1):
        for name, frame in spaces.items():
            k = candidates[name]
            models[name, 'KMeans'] = kmeans_models[name, k]
            models[name, 'Ward'] = AgglomerativeClustering(n_clusters=k, linkage='ward').fit(frame)
            models[name, 'GMM'] = GaussianMixture(
                n_components=k, covariance_type='full', n_init=5, max_iter=300,
                reg_covar=1e-6, random_state=42).fit(frame)
            reference = kmeans_models[name, k].labels_
            for algorithm in ['KMeans', 'Ward', 'GMM']:
                model = models[name, algorithm]
                labels = model.predict(frame) if algorithm == 'GMM' else model.labels_
                sampled = pd.Series(labels, index=frame.index).loc[silhouette_indices]
                counts = np.bincount(labels, minlength=k)
                rows.append({
                    'representacion': name, 'algoritmo': algorithm, 'grupos': np.unique(labels).size,
                    'filas_ajuste': len(frame),
                    'silhouette_muestra': silhouette_score(frame.loc[silhouette_indices], sampled),
                    'davies_bouldin': davies_bouldin_score(frame, labels),
                    'calinski_harabasz': calinski_harabasz_score(frame, labels),
                    'grupo_menor': counts.min(), 'grupo_mayor': counts.max(),
                    'ari_entrenamiento_vs_kmeans': adjusted_rand_score(reference, labels),
                })
                if algorithm == 'Ward':
                    continue  # Sin predict nativo: no inventamos asignaciones fuera del ajuste.
                validation = validation_spaces[name]
                predicted = model.predict(validation)
                groups = np.unique(predicted).size
                valid = 1 < groups < len(predicted)
                counts = np.bincount(predicted, minlength=k)
                validation_rows.append({
                    'representacion': name, 'algoritmo': algorithm, 'filas': len(validation),
                    'silhouette': silhouette_score(validation, predicted) if valid else np.nan,
                    'davies_bouldin': davies_bouldin_score(validation, predicted) if valid else np.nan,
                    'calinski_harabasz': calinski_harabasz_score(validation, predicted) if valid else np.nan,
                    'grupo_menor': counts.min(), 'grupo_mayor': counts.max(),
                })
    return pd.DataFrame(rows), pd.DataFrame(validation_rows), models


def compare_preparation(models, train_spaces, validation_spaces, stability_runs,
                        candidates, seeds=(7, 21, 42)):
    """Compara preparación fija/reaprendida con exactamente las mismas remuestras.

    Reutiliza los modelos reaprendidos del diagnóstico anterior. La rama fija usa
    preparación del entrenamiento completo: es un control diagnóstico, no una
    evaluación de una preparación ajustada exclusivamente dentro de la remuestra.
    """
    rows, fixed_runs = [], {}
    with threadpool_limits(limits=1):
        for name, k in candidates.items():
            baseline = models[name, k]
            base_labels = baseline.predict(validation_spaces[name])
            for seed in seeds:
                refitted = stability_runs[name, 'remuestra', seed]
                indices = refitted['fit_indices']
                fixed = clone(baseline).set_params(random_state=42)
                fixed.fit(train_spaces[name].loc[indices])
                labels = pd.Series(fixed.predict(validation_spaces[name]),
                                   index=validation_spaces[name].index)
                fixed_runs[name, seed] = {'model': fixed, 'fit_indices': indices,
                                          'validation_labels': labels}
                rows.append({
                    'representacion': name, 'semilla_muestra': seed,
                    'filas_ajuste': len(indices),
                    'ari_fija_vs_base': adjusted_rand_score(base_labels, labels),
                    'ari_reaprendida_vs_base': adjusted_rand_score(
                        base_labels, refitted['validation_labels']),
                    'ari_fija_vs_reaprendida': adjusted_rand_score(
                        labels, refitted['validation_labels']),
                    'grupo_menor_fija': np.bincount(labels, minlength=k).min(),
                    'grupo_menor_reaprendida': np.bincount(
                        refitted['validation_labels'], minlength=k).min(),
                })
    return pd.DataFrame(rows), fixed_runs


def diagnose_subsample(models, train_spaces, validation_spaces, fixed_runs,
                       candidates, seed=21):
    """Soluciones alternativas sobre una remuestra fija y en el mismo espacio.

    No cambia preparación, filas ni k. El objetivo se compara únicamente dentro
    de cada representación sobre las mismas filas de ajuste. No elige por ARI.
    """
    rows, runs = [], {}
    with threadpool_limits(limits=1):
        for name, k in candidates.items():
            baseline = models[name, k]
            indices = fixed_runs[name, seed]['fit_indices']
            subset = train_spaces[name].loc[indices]
            validation = validation_spaces[name]
            base_labels = baseline.predict(validation)
            variants = {
                'original_20_seed42': fixed_runs[name, seed]['model'],
                '20_seed7': clone(baseline).set_params(random_state=7),
                '20_seed21': clone(baseline).set_params(random_state=21),
                '100_seed42': clone(baseline).set_params(n_init=100, random_state=42),
                'centros_base': clone(baseline).set_params(
                    init=baseline.cluster_centers_.copy(), n_init=1, random_state=42),
            }
            for variant, model in variants.items():
                if variant != 'original_20_seed42':
                    model.fit(subset)
                labels = pd.Series(model.predict(validation), index=validation.index)
                counts = np.bincount(labels, minlength=k)
                rows.append({
                    'representacion': name, 'variante': variant,
                    'filas_ajuste': len(indices), 'inercia_por_fila': model.inertia_ / len(indices),
                    'ari_validacion_vs_base': adjusted_rand_score(base_labels, labels),
                    'grupo_menor_validacion': counts.min(),
                    'grupo_mayor_validacion': counts.max(), 'iteraciones': model.n_iter_,
                })
                runs[name, variant] = {'model': model, 'fit_indices': indices,
                                       'validation_labels': labels}
    return pd.DataFrame(rows), runs
