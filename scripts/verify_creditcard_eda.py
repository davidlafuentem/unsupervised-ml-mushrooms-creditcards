"""Verifica tarjetas; solo evalúa test con --include-test-evaluation explícito."""

import argparse
import ast
import copy
from pathlib import Path
import sys
import tempfile

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--save-outputs', action='store_true',
                        help='Guarda las salidas de los bloques verificados en el notebook local.')
    parser.add_argument('--include-preparation', action='store_true',
                        help='Incluye imputación y escalado aprendidos solo con entrenamiento.')
    parser.add_argument('--include-pca', action='store_true',
                        help='Incluye PCA de entrenamiento y sus gráficos, sin clustering.')
    parser.add_argument('--include-kmeans', action='store_true',
                        help='Incluye comparación inicial K-Means; sin selección final ni test.')
    parser.add_argument('--include-stability', action='store_true',
                        help='Incluye semillas, remuestras y validación; nunca evalúa test.')
    parser.add_argument('--include-sensitivity', action='store_true',
                        help='Compara preparación fija/reaprendida con las mismas remuestras.')
    parser.add_argument('--include-solutions', action='store_true',
                        help='Diagnostica inicializaciones alternativas en la remuestra 21.')
    parser.add_argument('--include-algorithms', action='store_true',
                        help='Incluye Ward, GMM y dendrograma; sin DBSCAN ni test.')
    parser.add_argument('--include-dbscan', action='store_true',
                        help='Incluye sensibilidad DBSCAN con ruido y cobertura; sin test.')
    parser.add_argument('--include-tsne', action='store_true',
                        help='Incluye mapa t-SNE exploratorio de entrenamiento; sin test.')
    parser.add_argument('--include-profiles', action='store_true',
                        help='Incluye perfiles originales y heatmap; sin anomalías ni test.')
    parser.add_argument('--include-isolation', action='store_true',
                        help='Incluye Isolation Forest exploratorio; nunca evalúa test.')
    parser.add_argument('--include-log-preparation', action='store_true',
                        help='Incluye la única alternativa logarítmica y su estabilidad; sin test.')
    parser.add_argument('--include-closure', action='store_true',
                        help='Incluye patrones descriptivos para el cierre educativo; sin test.')
    parser.add_argument('--include-test-evaluation', action='store_true',
                        help='Consulta test con la referencia ya fijada; no permite seleccionar ajustes.')
    args = parser.parse_args()
    if args.include_test_evaluation:
        args.include_closure = True
    if args.include_closure:
        args.include_log_preparation = True
    if args.include_log_preparation:
        args.include_isolation = True
    if args.include_isolation:
        args.include_profiles = True
    if args.include_profiles:
        args.include_tsne = True
    if args.include_tsne:
        args.include_dbscan = True
    if args.include_dbscan:
        args.include_algorithms = True
    if args.include_algorithms:
        args.include_solutions = True
    if args.include_solutions:
        args.include_sensitivity = True
    if args.include_sensitivity:
        args.include_stability = True
    if args.include_stability:
        args.include_kmeans = True
    if args.include_kmeans:
        args.include_pca = True
    if args.include_pca:
        args.include_preparation = True
    root = Path(__file__).resolve().parents[1]
    path = root / 'workshop-clustering-creditcard.ipynb'
    csv_path = root / 'data/credit_card.csv'
    original_csv = csv_path.read_bytes()
    original_notebook = path.read_bytes()
    notebook = nbformat.read(path, as_version=4)
    original_test_cells = copy.deepcopy([
        cell for cell in notebook.cells if 'test-evaluation' in cell.metadata.get('tags', [])])
    stop_id = 'e68f816e' if args.include_preparation else '7c1b231f'
    if args.include_pca:
        stop_id = '67c295e6'
    if args.include_kmeans:
        stop_id = 'a8e5c765'
    if args.include_stability:
        stop_id = 'cards-preparation-sensitivity-intro'
    if args.include_sensitivity:
        stop_id = 'cards-kmeans-solutions-intro'
    if args.include_solutions:
        stop_id = '801b5035'
    if args.include_algorithms:
        stop_id = 'cae0d9a1'
    if args.include_dbscan:
        stop_id = 'd5ebb805'
    if args.include_tsne:
        stop_id = '5469d1e1'
    if args.include_profiles:
        stop_id = 'ea1c4abe'
    if args.include_isolation:
        stop_id = 'cards-log-preparation-intro'
    if args.include_log_preparation:
        stop_id = 'cards-closure-patterns-intro'
    if args.include_closure:
        stop_id = 'cards-final-test-intro'
    if args.include_test_evaluation:
        stop_id = 'd323faa9'
    stop = next(i for i, cell in enumerate(notebook.cells) if cell.id == stop_id)
    partial = copy.deepcopy(notebook)
    partial.cells = partial.cells[:stop]
    if not args.include_test_evaluation:
        assert not any('test-evaluation' in cell.metadata.get('tags', []) for cell in partial.cells)
    fit_calls = []
    for cell in partial.cells:
        if cell.cell_type == 'code':
            code = '\n'.join(line for line in cell.source.splitlines()
                             if not line.lstrip().startswith('%'))
            calls = [node for node in ast.walk(ast.parse(code)) if isinstance(node, ast.Call)]
            fit_calls.extend((cell.id, node) for node in calls
                             if isinstance(node.func, ast.Attribute)
                             and node.func.attr in {'fit', 'fit_transform', 'fit_predict'})
    if args.include_preparation:
        assert len(fit_calls) == (2 if args.include_pca else 1) and fit_calls[0][0] == '52f519d3'
        fit = fit_calls[0][1]
        assert fit.func.attr == 'fit' and fit.func.value.id == 'preprocessor'
        assert len(fit.args) == 1 and ast.unparse(fit.args[0]) == 'df_train[FEATURE_COLUMNS]'
        if args.include_pca:
            assert fit_calls[1][0] == '93c2e7be'
            fit = fit_calls[1][1]
            assert fit.func.attr == 'fit_transform' and fit.func.value.id == 'pca'
            assert len(fit.args) == 1 and ast.unparse(fit.args[0]) == 'X_train'
    else:
        assert not fit_calls, 'El EDA no debe ajustar modelos ni transformaciones'
    check = nbformat.v4.new_code_cell('''
from sklearn.base import BaseEstimator

assert df.shape == (8950, 18)
assert df.equals(pd.read_csv('data/credit_card.csv'))
assert df['CUST_ID'].nunique() == 8950 and not df['CUST_ID'].isna().any()
assert df.duplicated().sum() == 0
assert len(FEATURE_COLUMNS) == 17 and 'CUST_ID' not in FEATURE_COLUMNS
assert all(pd.api.types.is_numeric_dtype(df_train[col]) for col in FEATURE_COLUMNS)
assert set(df.columns) == set(FEATURE_COLUMNS) | {'CUST_ID'}
assert (len(df_train), len(df_validation), len(df_test)) == (6265, 1342, 1343)
parts = [df_train, df_validation, df_test]
assert set().union(*(set(part.index) for part in parts)) == set(df.index)
for i, part in enumerate(parts):
    assert part.equals(df.loc[part.index])
    for other in parts[i + 1:]:
        assert set(part.index).isdisjoint(other.index)
        assert set(part['CUST_ID']).isdisjoint(other['CUST_ID'])
assert missing_summary['ausentes_dataset_completo'].sum() == 314
assert df_train['CREDIT_LIMIT'].isna().sum() == 1
assert df_train['MINIMUM_PAYMENTS'].isna().sum() == 233
assert df_train.isna().sum().sum() == 234
assert training_quality['infinitos'].sum() == 0
assert training_quality['negativos'].sum() == 0
assert df_train[FEATURE_COLUMNS].duplicated().sum() == 0
assert not df_train[FEATURE_COLUMNS].nunique(dropna=False).eq(1).any()
assert len(frequency_review) == 5
assert np.isclose(df_train['CASH_ADVANCE_FREQUENCY'].max(), 1.166667)
assert df_train['CASH_ADVANCE_FREQUENCY'].gt(1).sum() == 5
print('OK: esquema, original intacto, particiones, ausentes y controles de calidad.')
print(f'Entrenamiento={len(df_train)}, validación={len(df_validation)}, test={len(df_test)}')
print('Frecuencias > 1 en entrenamiento: 5; sin corrección automática.')
print('Sin categorías reales: precision y recall no aplicables.')
''')
    if args.include_preparation:
        check.source += '''
assert isinstance(preprocessor, Pipeline)
assert list(preprocessor.named_steps) == ['imputer', 'scaler']
imputer = preprocessor.named_steps['imputer']
scaler = preprocessor.named_steps['scaler']
assert isinstance(imputer, SimpleImputer) and imputer.strategy == 'median'
assert isinstance(scaler, StandardScaler)
assert preprocessor.feature_names_in_.tolist() == FEATURE_COLUMNS
assert np.allclose(imputer.statistics_, df_train[FEATURE_COLUMNS].median())
assert scaler.n_samples_seen_ == 6265
imputed_train = imputer.transform(df_train[FEATURE_COLUMNS])
assert np.allclose(scaler.mean_, imputed_train.mean(axis=0))
assert np.allclose(scaler.var_, imputed_train.var(axis=0, ddof=0))
for raw, prepared in [(df_train, X_train), (df_validation, X_validation), (df_test, X_test)]:
    assert prepared.shape == (len(raw), 17)
    assert prepared.index.equals(raw.index)
    assert prepared.columns.tolist() == FEATURE_COLUMNS
    assert np.isfinite(prepared.to_numpy()).all() and not prepared.isna().any().any()
    recovered = scaler.inverse_transform(prepared)
    expected = imputer.transform(raw[FEATURE_COLUMNS])
    assert np.allclose(recovered, expected)
    observed = raw[FEATURE_COLUMNS].notna().to_numpy()
    assert np.array_equal(expected[observed], raw[FEATURE_COLUMNS].to_numpy()[observed])
assert X is X_train
assert np.allclose(X_train.mean(), 0, atol=1e-10)
assert np.allclose(X_train.std(ddof=0), 1, atol=1e-10)
assert np.allclose(training_scaled_check['media_escalada'], X_train.mean())
assert np.allclose(preparation_parameters['mediana_aprendida'], imputer.statistics_)
# Prueba sintética: ausente y extremo nuevos se transforman sin reaprender parámetros.
probe = df_train[FEATURE_COLUMNS].iloc[:1].copy()
probe.loc[:, 'MINIMUM_PAYMENTS'] = np.nan
probe.loc[:, 'CREDIT_LIMIT'] = 1e9
before = [imputer.statistics_.copy(), scaler.mean_.copy(), scaler.scale_.copy()]
probe_encoded = preprocessor.transform(probe)
assert np.isfinite(probe_encoded).all()
probe_recovered = scaler.inverse_transform(probe_encoded)
assert np.isclose(probe_recovered[0, FEATURE_COLUMNS.index('MINIMUM_PAYMENTS')],
                  imputer.statistics_[FEATURE_COLUMNS.index('MINIMUM_PAYMENTS')])
assert np.isclose(probe_recovered[0, FEATURE_COLUMNS.index('CREDIT_LIMIT')], 1e9)
assert np.array_equal(before[0], imputer.statistics_)
assert np.array_equal(before[1], scaler.mean_) and np.array_equal(before[2], scaler.scale_)
print('OK: mediana y escalado de entrenamiento, índices, finitud e inversa; datos observados conservados.')
print(preparation_summary.to_string())
print(preparation_parameters.loc[['CREDIT_LIMIT', 'MINIMUM_PAYMENTS']].to_string())
print('Mayor magnitud estandarizada en entrenamiento:', X_train.abs().max().max())
'''
        if not args.include_pca:
            check.source += '\nassert not any(isinstance(value, (PCA, KMeans)) for value in list(globals().values()))\n'
    else:
        check.source += '\nassert not any(isinstance(value, BaseEstimator) for value in list(globals().values()))\n'
    if args.include_pca:
        check.source += '''
assert pca.n_samples_ == 6265 and pca.n_features_in_ == pca.n_components_ == 17
assert pca.feature_names_in_.tolist() == FEATURE_COLUMNS
assert np.allclose(pca.mean_, X_train.mean())
assert X_train_pca_full.shape == (6265, 17)
assert X_train_pca_full.index.equals(X_train.index)
assert X_train_pca.shape == (6265, 2) and X_train_pca.index.equals(X_train.index)
assert X_train_pca.equals(X_train_pca_full.iloc[:, :2])
assert np.isfinite(X_train_pca_full.to_numpy()).all()
assert np.allclose(X_train_pca_full, pca.transform(X_train))
assert np.allclose(pca.inverse_transform(X_train_pca_full), X_train, atol=1e-10)
assert np.allclose(pca.components_ @ pca.components_.T, np.eye(17), atol=1e-10)
assert np.allclose(X_train_pca_full.mean(), 0, atol=1e-10)
assert np.allclose(X_train_pca_full.var(ddof=1) / X_train.var(ddof=1).sum(),
                   pca.explained_variance_ratio_)
assert np.isclose(pca.explained_variance_ratio_.sum(), 1)
assert np.all(np.diff(pca.explained_variance_ratio_) <= 1e-12)
assert np.allclose(pca_variance['varianza_entrenamiento_porcentaje'],
                   pca.explained_variance_ratio_ * 100)
assert PCA_VARIANCE_TARGET == 0.80 and 1 <= n_components_80 <= 17
assert pca_cumulative[n_components_80 - 1] >= PCA_VARIANCE_TARGET
if n_components_80 > 1:
    assert pca_cumulative[n_components_80 - 2] < PCA_VARIANCE_TARGET
assert pca_loadings.shape == (17, 17) and pca_loadings.columns.tolist() == FEATURE_COLUMNS
assert 0 < pca_zoom_mask.sum() < len(X_train)
assert pca_zoom_mask.index.equals(X_train.index)
assert X is X_train and X_train.shape == (6265, 17)
print('OK: PCA ajustado solo en entrenamiento, varianza, direcciones, reconstrucción y zoom.')
print(f'PC1={pca_variance.iloc[0, 1]:.4f} %, PC2={pca_variance.iloc[1, 1]:.4f} %; '
      f'2D={pca_cumulative[1] * 100:.4f} %')
print(f'Referencia 80 %: {n_components_80} componentes, '
      f'{pca_cumulative[n_components_80 - 1] * 100:.4f} %; puntos dentro del zoom: {pca_zoom_mask.sum()}')
'''
        if not args.include_kmeans:
            check.source += '\nassert not any(isinstance(value, KMeans) for value in list(globals().values()))\n'
    if args.include_kmeans:
        check.source += '''
assert kmeans_comparison.shape[0] == 22 and len(kmeans_models) == 22
assert len(silhouette_indices) == 1500 and silhouette_indices.is_unique
assert set(silhouette_indices).issubset(X_train.index)
assert set(silhouette_indices).isdisjoint(X_test.index)
assert set(silhouette_indices).isdisjoint(X_validation.index)
for name, frame in kmeans_spaces.items():
    assert frame.index.equals(X_train.index)
    for k in range(2, 13):
        model = kmeans_models[name, k]
        assert model.n_features_in_ == frame.shape[1]
        assert len(model.labels_) == 6265 and np.unique(model.labels_).size == k
        assert model.n_init == 20 and model.random_state == 42
        assert model.n_iter_ < model.max_iter
        assert np.array_equal(model.predict(frame), model.labels_)
        residual = frame.to_numpy() - model.cluster_centers_[model.labels_]
        assert np.isclose(np.square(residual).sum(), model.inertia_)
    results = kmeans_comparison.query('representacion == @name').sort_values('k')
    assert results['k'].tolist() == list(range(2, 13))
    assert np.isfinite(results.select_dtypes('number')).all().all()
    assert results['silhouette_muestra'].between(-1, 1).all()
    assert (results['grupo_menor_filas'] > 0).all()
assert X is X_train and X.shape == (6265, 17)
print('OK: 22 ajustes K-Means solo de entrenamiento; índices, centros, inercia y tamaños.')
print(kmeans_candidates.to_string(index=False))
'''
    if args.include_stability:
        check.source += '''
from sklearn.metrics import adjusted_rand_score
assert len(kmeans_stability) == len(kmeans_stability_runs) == 12
assert len(kmeans_profile_sizes) == 12
for (name, mode, seed), run in kmeans_stability_runs.items():
    indices = run['fit_indices']
    assert set(indices).issubset(df_train.index) and indices.is_unique
    assert set(indices).isdisjoint(df_validation.index)
    assert set(indices).isdisjoint(df_test.index)
    assert len(indices) == (5012 if mode == 'remuestra' else 6265)
    model, prep, projection = run['model'], run['preprocessor'], run['pca']
    assert np.allclose(prep.named_steps['imputer'].statistics_,
                       df_train.loc[indices, FEATURE_COLUMNS].median())
    assert prep.named_steps['scaler'].n_samples_seen_ == len(indices)
    validation = prep.transform(df_validation[FEATURE_COLUMNS])
    if name == 'pca_80':
        assert projection.n_samples_ == len(indices)
        # El PCA base conserva 17 direcciones; el modelo usa solo las primeras siete.
        if hasattr(projection, 'feature_names_in_'):
            validation = pd.DataFrame(validation, columns=projection.feature_names_in_)
        validation = projection.transform(validation)[:, :n_components_80]
    if hasattr(model, 'feature_names_in_'):
        validation = pd.DataFrame(validation, columns=model.feature_names_in_)
    labels = run['validation_labels']
    assert labels.index.equals(df_validation.index) and len(labels) == 1342
    assert np.array_equal(model.predict(validation), labels)
    assert model.n_iter_ < model.max_iter
    baseline = kmeans_stability_runs[name, 'base', 42]['validation_labels']
    row = kmeans_stability.query(
        'representacion == @name and prueba == @mode and semilla == @seed').iloc[0]
    assert np.isclose(row['ari_validacion_vs_base'], adjusted_rand_score(baseline, labels))
    assert np.isclose(row['distancia_cuadrada_media_validacion'],
                       np.square(model.transform(validation).min(axis=1)).mean())
    if mode == 'semilla':
        assert prep is preprocessor and model.random_state == seed
    if mode == 'remuestra':
        assert prep is not preprocessor and model.random_state == 42
        if projection is not None:
            assert projection is not pca and projection.n_components_ == 7
for (name, partition), profile in kmeans_profiles.items():
    raw = df_train if partition == 'entrenamiento' else df_validation
    labels = (pd.Series(kmeans_models[name, candidate_k[name]].labels_, index=raw.index)
              if partition == 'entrenamiento'
              else kmeans_stability_runs[name, 'base', 42]['validation_labels'])
    pd.testing.assert_frame_equal(profile, raw[FEATURE_COLUMNS].groupby(labels.rename('grupo')).median())
    sizes = kmeans_profile_sizes.query('representacion == @name and particion == @partition')
    assert sizes['filas'].sum() == len(raw) and np.isclose(sizes['porcentaje'].sum(), 100)
assert np.isfinite(kmeans_stability.select_dtypes('number')).all().all()
print('OK: semillas, remuestras de 5012 filas, preparación reaprendida y validación sin ajuste.')
print(kmeans_stability.to_string(index=False))
print(kmeans_profile_sizes.to_string(index=False))
'''
    if args.include_sensitivity:
        check.source += '''
assert len(kmeans_preparation_comparison) == len(kmeans_fixed_runs) == 6
for (name, seed), run in kmeans_fixed_runs.items():
    previous = kmeans_stability_runs[name, 'remuestra', seed]
    assert run['fit_indices'].equals(previous['fit_indices'])
    assert len(run['fit_indices']) == 5012
    assert set(run['fit_indices']).isdisjoint(df_validation.index)
    assert set(run['fit_indices']).isdisjoint(df_test.index)
    model, labels = run['model'], run['validation_labels']
    assert model.random_state == 42 and model.n_init == 20 and model.n_clusters == 3
    assert model.n_iter_ < model.max_iter
    assert labels.index.equals(df_validation.index)
    assert np.array_equal(model.predict(kmeans_validation_spaces[name]), labels)
    residuals = (kmeans_spaces[name].loc[run['fit_indices']].to_numpy()
                 - model.cluster_centers_[model.labels_])
    assert np.isclose(np.square(residuals).sum(), model.inertia_)
    base = kmeans_stability_runs[name, 'base', 42]['validation_labels']
    row = kmeans_preparation_comparison.query(
        'representacion == @name and semilla_muestra == @seed').iloc[0]
    assert np.isclose(row['ari_fija_vs_base'], adjusted_rand_score(base, labels))
    assert np.isclose(row['ari_reaprendida_vs_base'],
                       adjusted_rand_score(base, previous['validation_labels']))
    assert np.isclose(row['ari_fija_vs_reaprendida'],
                       adjusted_rand_score(labels, previous['validation_labels']))
assert np.isfinite(kmeans_preparation_comparison.select_dtypes('number')).all().all()
print('OK: mismas remuestras y orden; preparación fija frente a reaprendida, sin test.')
print(kmeans_preparation_comparison.to_string(index=False))
'''
    if args.include_solutions:
        check.source += '''
assert len(kmeans_solutions) == len(kmeans_solution_runs) == 10
for (name, variant), run in kmeans_solution_runs.items():
    indices = run['fit_indices']
    assert indices.equals(kmeans_fixed_runs[name, 21]['fit_indices'])
    assert len(indices) == 5012 and set(indices).isdisjoint(df_validation.index)
    assert set(indices).isdisjoint(df_test.index)
    model, labels = run['model'], run['validation_labels']
    assert model.n_clusters == 3 and model.n_iter_ < model.max_iter
    assert labels.index.equals(df_validation.index)
    assert np.array_equal(model.predict(kmeans_validation_spaces[name]), labels)
    residual = kmeans_spaces[name].loc[indices].to_numpy() - model.cluster_centers_[model.labels_]
    assert np.isclose(np.square(residual).sum(), model.inertia_)
    row = kmeans_solutions.query('representacion == @name and variante == @variant').iloc[0]
    assert np.isclose(row['inercia_por_fila'], model.inertia_ / 5012)
    base = kmeans_stability_runs[name, 'base', 42]['validation_labels']
    assert np.isclose(row['ari_validacion_vs_base'], adjusted_rand_score(base, labels))
    assert kmeans_solution_crosscounts[name, variant].to_numpy().sum() == 1342
    pd.testing.assert_frame_equal(kmeans_solution_profiles[name, variant],
        df_validation[FEATURE_COLUMNS].groupby(labels.rename('grupo_variante')).median())
    if variant == 'centros_base':
        assert model.n_init == 1
        assert np.array_equal(model.init, kmeans_models[name, 3].cluster_centers_)
    elif variant == '100_seed42':
        assert model.n_init == 100 and model.random_state == 42
    elif variant == 'original_20_seed42':
        assert model is kmeans_fixed_runs[name, 21]['model']
    else:
        assert model.n_init == 20 and model.random_state == int(variant.split('seed')[1])
print('OK: soluciones sobre las mismas filas, preparación fija, objetivos y perfiles verificables.')
print(kmeans_solutions.to_string(index=False))
'''
    if args.include_algorithms:
        check.source += '''
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from scipy.cluster.hierarchy import fcluster
assert len(algorithm_comparison) == len(algorithm_models) == 6
assert len(algorithm_validation) == 4 and gmm_diagnostics['convergio'].all()
for (name, algorithm), model in algorithm_models.items():
    frame = kmeans_spaces[name]
    assert model.n_features_in_ == frame.shape[1]
    labels = model.predict(frame) if algorithm == 'GMM' else model.labels_
    assert len(labels) == 6265 and np.unique(labels).size == 3
    row = algorithm_comparison.query('representacion == @name and algoritmo == @algorithm').iloc[0]
    sampled = pd.Series(labels, index=frame.index).loc[silhouette_indices]
    assert np.isclose(row['silhouette_muestra'], silhouette_score(frame.loc[silhouette_indices], sampled))
    assert np.isclose(row['davies_bouldin'], davies_bouldin_score(frame, labels))
    assert np.isclose(row['calinski_harabasz'], calinski_harabasz_score(frame, labels))
    assert row['grupo_menor'] == np.bincount(labels).min()
    if algorithm == 'Ward':
        assert not hasattr(model, 'predict') and model.linkage == 'ward'
    else:
        valid = kmeans_validation_spaces[name]
        predicted = model.predict(valid)
        row = algorithm_validation.query('representacion == @name and algoritmo == @algorithm').iloc[0]
        assert row['filas'] == 1342
        assert np.isclose(row['silhouette'], silhouette_score(valid, predicted))
    if algorithm == 'GMM':
        assert model.random_state == 42 and model.n_init == 5 and model.covariance_type == 'full'
        assert model.converged_ and model.n_iter_ <= 300
assert len(dendrogram_indices) == 500 and dendrogram_indices.is_unique
assert set(dendrogram_indices).issubset(X_train.index)
assert set(dendrogram_indices).isdisjoint(df_validation.index)
assert set(dendrogram_indices).isdisjoint(df_test.index)
assert ward_linkage.shape == (499, 4) and np.isfinite(ward_linkage).all()
assert np.unique(fcluster(ward_linkage, t=ward_cut_height, criterion='distance')).size == 3
print('OK: comparación de seis modelos, validación sin reajuste y dendrograma.')
print(algorithm_comparison.to_string(index=False))
print(algorithm_validation.to_string(index=False))
print(gmm_diagnostics.to_string(index=False))
'''
    if args.include_dbscan:
        check.source += '''
from sklearn.neighbors import NearestNeighbors
assert len(dbscan_indices) == 2000 and dbscan_indices.is_unique
assert set(dbscan_indices).issubset(X_train.index)
assert set(dbscan_indices).isdisjoint(df_validation.index)
assert set(dbscan_indices).isdisjoint(df_test.index)
assert len(dbscan_comparison) == len(dbscan_models) == 6
for (name, percentile), model in dbscan_models.items():
    frame = kmeans_spaces[name].loc[dbscan_indices]
    distances = NearestNeighbors(n_neighbors=10).fit(frame).kneighbors(frame)[0][:, -1]
    assert np.allclose(distances, dbscan_neighbor_distances[name])
    assert np.isclose(model.eps, np.percentile(distances, percentile))
    assert model.min_samples == 10 and model.metric == 'euclidean'
    assert not hasattr(model, 'predict') and len(model.labels_) == 2000
    assert model.n_features_in_ == frame.shape[1]
    mask = model.labels_ != -1
    labels = model.labels_[mask]
    groups = np.unique(labels).size
    row = dbscan_comparison.query('representacion == @name and percentil_radio == @percentile').iloc[0]
    assert row['grupos'] == groups and row['ruido_filas'] == (~mask).sum()
    assert np.isclose(row['cobertura_porcentaje'], mask.mean() * 100)
    assert row['nucleos_filas'] + row['borde_filas'] == mask.sum()
    assert mask[model.core_sample_indices_].all()
    assert np.allclose(model.components_, frame.iloc[model.core_sample_indices_])
    if 1 < groups < len(labels):
        assert np.isclose(row['silhouette_sin_ruido'], silhouette_score(frame.loc[mask], labels))
        assert np.isclose(row['davies_bouldin_sin_ruido'], davies_bouldin_score(frame.loc[mask], labels))
        assert np.isclose(row['calinski_harabasz_sin_ruido'], calinski_harabasz_score(frame.loc[mask], labels))
    else:
        assert row[['silhouette_sin_ruido', 'davies_bouldin_sin_ruido',
                    'calinski_harabasz_sin_ruido']].isna().all()
print('OK: seis DBSCAN, misma muestra, radios, ruido, cobertura y métricas sin ruido.')
print(dbscan_comparison.to_string(index=False))
'''
    if args.include_tsne:
        check.source += '''
assert tsne_indices.equals(dbscan_indices) and len(tsne_indices) == 2000
assert set(tsne_indices).issubset(X_train.index)
assert set(tsne_indices).isdisjoint(df_validation.index)
assert set(tsne_indices).isdisjoint(df_test.index)
pd.testing.assert_frame_equal(tsne_input, X_train.loc[tsne_indices])
assert tsne_input.shape == (2000, 17)
assert tsne_coordinates.shape == (2000, 2)
assert tsne_coordinates.index.equals(tsne_indices)
assert np.isfinite(tsne_coordinates.to_numpy()).all()
assert tsne_model.n_features_in_ == 17 and tsne_model.n_components == 2
assert tsne_model.feature_names_in_.tolist() == FEATURE_COLUMNS
assert tsne_model.perplexity == 30 and tsne_model.random_state == 42
assert tsne_model.init == 'pca' and tsne_model.learning_rate == 'auto'
assert tsne_model.max_iter == 1000 and np.isfinite(tsne_model.kl_divergence_)
assert visualization_model is kmeans_models['atributos_17', 3]
assert visualization_labels.index.equals(tsne_indices)
assert np.array_equal(visualization_labels, visualization_model.predict(tsne_input))
assert visualization_counts.sum() == 2000
pd.testing.assert_frame_equal(pca_sample, X_train_pca.loc[tsne_indices])
print('OK: t-SNE sin etiquetas, 17 atributos, misma muestra/colores que PCA y sin test.')
print(visualization_counts.to_string())
'''
    if args.include_profiles:
        check.source += '''
assert len(profile_mean_tables) == len(profile_heatmaps) == len(profile_observed_counts) == 4
for (name, partition), means in profile_mean_tables.items():
    raw = df_train if partition == 'entrenamiento' else df_validation
    labels = (pd.Series(kmeans_models[name, 3].labels_, index=raw.index) if partition == 'entrenamiento'
              else kmeans_stability_runs[name, 'base', 42]['validation_labels'])
    grouped = raw[FEATURE_COLUMNS].groupby(labels.rename('grupo'))
    pd.testing.assert_frame_equal(means, grouped.mean())
    pd.testing.assert_frame_equal(profile_observed_counts[name, partition], grouped.count())
    pd.testing.assert_frame_equal(kmeans_profiles[name, partition], grouped.median())
    assert means.shape == (3, 17) and means.columns.tolist() == FEATURE_COLUMNS
    assert np.array_equal(profile_observed_counts[name, partition].sum(), raw[FEATURE_COLUMNS].count())
    center, spread = profile_heatmap_references[name]
    pd.testing.assert_series_equal(center, profile_mean_tables[name, 'entrenamiento'].mean())
    pd.testing.assert_series_equal(spread, profile_mean_tables[name, 'entrenamiento'].std(ddof=0).replace(0, 1))
    pd.testing.assert_frame_equal(profile_heatmaps[name, partition], (means - center) / spread)
    assert np.isfinite(profile_heatmaps[name, partition]).all().all()
print('OK: perfiles en atributos originales, medianas reutilizadas, ausentes y referencia de heatmap.')
print('Medias de entrenamiento, 17 atributos:')
print(profile_mean_tables['atributos_17', 'entrenamiento'].to_string())
print('Medianas de entrenamiento, 17 atributos:')
print(kmeans_profiles['atributos_17', 'entrenamiento'].to_string())
'''
    if args.include_isolation:
        check.source += '''
assert isolation_model.n_estimators == len(isolation_model.estimators_) == 200
assert isolation_model.max_samples_ == 256 and isolation_model.random_state == 42
assert isolation_model.contamination == 0.02 and isolation_model.n_features_in_ == 17
assert isolation_model.feature_names_in_.tolist() == FEATURE_COLUMNS
for partition, frame, raw in [('entrenamiento', X_train, df_train), ('validacion', X_validation, df_validation)]:
    result = isolation_results[partition]
    assert result.index.equals(frame.index) and len(result) == len(frame)
    assert set(result.index).isdisjoint(df_test.index)
    assert np.isfinite(result.to_numpy()).all() and set(result['senal']).issubset({-1, 1})
    assert np.allclose(result['score_samples'], isolation_model.score_samples(frame))
    assert np.allclose(result['decision_function'], result['score_samples'] - isolation_model.offset_)
    assert np.array_equal(result['senal'], isolation_model.predict(frame))
    assert np.array_equal(result['senal'].eq(-1), result['decision_function'].lt(0))
    row = isolation_summary.query('particion == @partition').iloc[0]
    assert row['senalados'] == result['senal'].eq(-1).sum()
    assert np.isclose(row['porcentaje_senalado'], result['senal'].eq(-1).mean() * 100)
    pd.testing.assert_frame_equal(isolation_profiles[partition], raw[FEATURE_COLUMNS].groupby(result['senal']).median())
scores = isolation_results['entrenamiento']['score_samples']
assert np.isclose(isolation_model.offset_, np.percentile(scores, 2))
assert isolation_example_indices.equals(scores.nsmallest(5).index)
assert set(isolation_example_indices).issubset(df_train.index)
assert isolation_examples[FEATURE_COLUMNS].equals(df_train.loc[isolation_example_indices, FEATURE_COLUMNS])
print('OK: detector, umbral de entrenamiento, puntuaciones, perfiles y originales intactos.')
print(isolation_summary.to_string(index=False))
print('Medianas de entrenamiento por señal:')
print(isolation_profiles['entrenamiento'].to_string())
'''
    if args.include_log_preparation:
        check.source += '''
from scripts.creditcard_clustering import log_amounts
assert len(LOG_AMOUNT_COLUMNS) == 8 and len(set(LOG_AMOUNT_COLUMNS)) == 8
positions = [FEATURE_COLUMNS.index(col) for col in LOG_AMOUNT_COLUMNS]
probe_log = np.ones((2, 17)) * 100
probe_log[0] = 0
probe_log_original = probe_log.copy()
transformed_probe = log_amounts(probe_log, positions)
assert np.array_equal(probe_log, probe_log_original)
assert np.array_equal(transformed_probe[0], np.zeros(17))
assert np.allclose(transformed_probe[1, positions], np.log1p(100))
other_positions = [i for i in range(17) if i not in positions]
assert np.array_equal(transformed_probe[:, other_positions], probe_log[:, other_positions])
negative = probe_log.copy()
negative[0, positions[0]] = -1
try:
    log_amounts(negative, positions)
except ValueError:
    pass
else:
    raise AssertionError('La transformación debe rechazar importes negativos.')
assert list(preprocessor.named_steps) == ['imputer', 'scaler']
assert list(log_preprocessor.named_steps) == ['imputer', 'log_importes', 'scaler']
assert log_preprocessor is not preprocessor and log_pca is not pca
assert len(log_stability) == len(log_runs) == 12 and len(log_comparison) == 4
assert log_pca.n_samples_ == 6265 and log_pca.n_components_ == 17
assert n_components_80 == 7 and log_train_spaces['pca_7'].shape == (6265, 7)
untouched_columns = [FEATURE_COLUMNS[i] for i in other_positions]
assert np.allclose(log_train_spaces['atributos_17'][untouched_columns], X_train[untouched_columns])
assert np.allclose(log_validation_spaces['atributos_17'][untouched_columns], X_validation[untouched_columns])
for (name, mode, seed), run in log_runs.items():
    original_name = name if name == 'atributos_17' else 'pca_80'
    baseline_run = kmeans_stability_runs[original_name, mode, seed]
    assert run['fit_indices'].equals(baseline_run['fit_indices'])
    indices = run['fit_indices']
    assert len(indices) == (5012 if mode == 'remuestra' else 6265)
    assert set(indices).issubset(df_train.index)
    assert set(indices).isdisjoint(df_validation.index) and set(indices).isdisjoint(df_test.index)
    prep, projection, model = run['preprocessor'], run['pca'], run['model']
    assert model.n_clusters == 3 and model.n_init == 20
    assert model.random_state == (seed if mode == 'semilla' else 42)
    assert model.n_iter_ < model.max_iter
    assert list(prep.named_steps) == ['imputer', 'log_importes', 'scaler']
    assert prep.named_steps['log_importes'].kw_args['positions'] == positions
    assert np.allclose(prep.named_steps['imputer'].statistics_,
                       df_train.loc[indices, FEATURE_COLUMNS].median())
    imputed = prep.named_steps['imputer'].transform(df_train.loc[indices, FEATURE_COLUMNS])
    logged = prep.named_steps['log_importes'].transform(imputed)
    assert np.allclose(logged[:, positions], np.log1p(imputed[:, positions]))
    assert np.array_equal(logged[:, other_positions], imputed[:, other_positions])
    scaler = prep.named_steps['scaler']
    assert scaler.n_samples_seen_ == len(indices)
    assert np.allclose(scaler.mean_, logged.mean(axis=0))
    assert np.allclose(scaler.var_, logged.var(axis=0, ddof=0))
    recovered = scaler.inverse_transform(prep.transform(df_train.loc[indices, FEATURE_COLUMNS]))
    recovered[:, positions] = np.expm1(recovered[:, positions])
    assert np.allclose(recovered, imputed)
    valid = prep.transform(df_validation[FEATURE_COLUMNS])
    if projection is not None:
        assert projection.n_samples_ == len(indices)
        if hasattr(projection, 'feature_names_in_'):
            valid = pd.DataFrame(valid, columns=projection.feature_names_in_)
        valid = projection.transform(valid)[:, :7]
    if hasattr(model, 'feature_names_in_'):
        valid = pd.DataFrame(valid, columns=model.feature_names_in_)
    labels = run['validation_labels']
    assert labels.index.equals(df_validation.index)
    assert np.array_equal(model.predict(valid), labels)
    row = log_stability.query('representacion == @name and prueba == @mode and semilla == @seed').iloc[0]
    reference = log_runs[name, 'base', 42]['validation_labels']
    assert np.isclose(row['ari_validacion_vs_base'], adjusted_rand_score(reference, labels))
    assert np.isclose(row['silhouette_validacion'], silhouette_score(valid, labels))
for _, row in log_comparison.iterrows():
    is_log = row['preparacion'] == 'log_importes'
    name = 'atributos_17' if row['representacion'] == '17_atributos' else ('pca_7' if is_log else 'pca_80')
    table, runs = (log_stability, log_runs) if is_log else (kmeans_stability, kmeans_stability_runs)
    sample_values = table.query('representacion == @name and prueba == "remuestra"')['ari_validacion_vs_base']
    assert np.isclose(row['ari_minimo_remuestras'], sample_values.min())
    assert np.isclose(row['ari_mediano_remuestras'], sample_values.median())
    labels = runs[name, 'base', 42]['validation_labels']
    assert np.isclose(row['silhouette_validacion_17_original'], silhouette_score(X_validation, labels))
for (name, partition), profile in log_profiles.items():
    raw = df_train if partition == 'entrenamiento' else df_validation
    labels = (pd.Series(log_models[name, 3].labels_, index=raw.index) if partition == 'entrenamiento'
              else log_runs[name, 'base', 42]['validation_labels'])
    pd.testing.assert_frame_equal(profile, raw[FEATURE_COLUMNS].groupby(labels.rename('grupo_log')).median())
    sizes = log_sizes.query('representacion == @name and particion == @partition')
    assert sizes['filas'].sum() == len(raw) and np.isclose(sizes['porcentaje'].sum(), 100)
assert log_prior_criteria['mejora_peor_ARI_remuestras'] == (
    alternative_row['ari_minimo_remuestras'] > original_row['ari_minimo_remuestras'])
assert log_prior_criteria['no_empeora_mediana_ARI'] == (
    alternative_row['ari_mediano_remuestras'] >= original_row['ari_mediano_remuestras'])
assert log_prior_criteria['no_empeora_silhouette_comun'] == (
    alternative_row['silhouette_validacion_17_original'] >= original_row['silhouette_validacion_17_original'])
print('OK: alternativa única, log solo en ocho importes, mismas remuestras y comparación común.')
print(log_comparison.to_string(index=False))
print(log_stability.to_string(index=False))
print(log_sizes.to_string(index=False))
print(log_prior_criteria.to_string())
print(log_base_agreement.to_string())
print('Variación de entrenamiento log con siete componentes:', log_pca.explained_variance_ratio_[:7].sum())
print('Medianas log de entrenamiento (17 atributos):')
print(log_profiles['atributos_17', 'entrenamiento'].to_string())
'''
    if args.include_closure:
        check.source += '''
assert len(closure_patterns) == len(closure_labels) == 4 and len(closure_group_sizes) == 12
pattern_probe = pd.DataFrame({'importe': [0., 2., np.nan, 4.]})
pattern_probe_before = pattern_probe.copy(deep=True)
pattern_probe_labels = pd.Series([0, 0, 0, 1], index=pattern_probe.index)
pattern_probe_result = describe_patterns(pattern_probe, pattern_probe_labels)
probe_row = pattern_probe_result.query('grupo == 0').iloc[0]
assert probe_row['clientes_grupo'] == 3 and probe_row['observados'] == 2 and probe_row['ausentes'] == 1
assert probe_row['porcentaje_cero_observados'] == probe_row['porcentaje_positivo_observados'] == 50
assert probe_row['p25'] == 0.5 and probe_row['mediana'] == 1 and probe_row['p75'] == 1.5
pd.testing.assert_frame_equal(pattern_probe, pattern_probe_before)
for (configuration, partition), labels in closure_labels.items():
    raw = df_train if partition == 'entrenamiento' else df_validation
    assert labels.index.equals(raw.index) and set(labels.index).isdisjoint(df_test.index)
    patterns = closure_patterns[configuration, partition]
    assert len(patterns) == 51 and set(patterns['atributo']) == set(FEATURE_COLUMNS)
    for _, row in patterns.iterrows():
        observed = raw.loc[labels.eq(row['grupo']), row['atributo']].dropna()
        assert row['observados'] == len(observed)
        assert row['clientes_grupo'] == labels.eq(row['grupo']).sum()
        assert row['ausentes'] + row['observados'] == row['clientes_grupo']
        assert np.isclose(row['p25'], observed.quantile(0.25))
        assert np.isclose(row['mediana'], observed.median())
        assert np.isclose(row['p75'], observed.quantile(0.75))
        assert np.isclose(row['porcentaje_cero_observados'], observed.eq(0).mean() * 100)
        assert np.isclose(row['porcentaje_positivo_observados'], observed.gt(0).mean() * 100)
    sizes = closure_group_sizes.query('configuracion == @configuration and particion == @partition')
    assert sizes['clientes'].sum() == len(raw) and np.isclose(sizes['porcentaje'].sum(), 100)
print('OK: cierre descriptivo, cuartiles, presencia de comportamiento y denominadores originales.')
for key, table in closure_patterns.items():
    print(key)
    print(table[table['atributo'].isin(closure_display_columns)].to_string(index=False))
print(closure_group_sizes.to_string(index=False))
'''
    if args.include_test_evaluation:
        check.source += '''
assert FINAL_REFERENCE_SPEC['componentes_pca_conservadas'] == 7
assert FINAL_REFERENCE_SPEC['grupos'] == 3 and FINAL_REFERENCE_SPEC['n_init'] == 20
assert FINAL_REFERENCE_SPEC['random_state'] == 42
assert final_reference_model is log_models['pca_7', 3]
assert len(final_reference_model.labels_) == 6265
assert final_test_result['digest_before'] == final_test_result['digest_after'] == final_reference_digest
assert fitted_reference_digest(log_preprocessor, log_pca, final_reference_model) == final_reference_digest
labels = final_test_result['labels']
projected = final_test_result['projected']
assert labels.index.equals(df_test.index) and len(labels) == 1343
assert set(labels.index).isdisjoint(df_train.index)
assert set(labels.index).isdisjoint(df_validation.index)
assert projected.shape == (1343, 7) and projected.index.equals(df_test.index)
assert final_test_result['prepared'].shape == (1343, 17)
assert np.isfinite(projected.to_numpy()).all()
assert np.allclose(final_test_result['prepared'], log_preprocessor.transform(df_test[FEATURE_COLUMNS]))
expected_pca = log_pca.transform(final_test_result['prepared'])[:, :7]
assert np.allclose(projected, expected_pca)
assert np.array_equal(labels, final_reference_model.predict(projected))
expected_distance = np.square(projected.to_numpy() - final_reference_model.cluster_centers_[labels]).sum(axis=1)
assert np.allclose(final_test_result['squared_distances'], expected_distance)
assert np.isclose(final_test_result['metrics']['distancia_cuadrada_media'], expected_distance.mean())
if 1 < labels.nunique() < len(labels):
    assert np.isclose(final_test_result['metrics']['silhouette'], silhouette_score(projected, labels))
    assert np.isclose(final_test_result['metrics']['davies_bouldin'], davies_bouldin_score(projected, labels))
    assert np.isclose(final_test_result['metrics']['calinski_harabasz'], calinski_harabasz_score(projected, labels))
assert final_test_sizes['clientes'].sum() == 1343
assert np.isclose(final_test_sizes['porcentaje'].sum(), 100)
pd.testing.assert_series_equal(final_test_sizes['clientes'], labels.value_counts().sort_index().rename('clientes'))
for _, row in final_test_patterns.iterrows():
    observed = df_test.loc[labels.eq(row['grupo']), row['atributo']].dropna()
    assert row['observados'] == len(observed)
    assert np.isclose(row['mediana'], observed.median())
    assert np.isclose(row['p25'], observed.quantile(0.25)) and np.isclose(row['p75'], observed.quantile(0.75))
    assert np.isclose(row['porcentaje_positivo_observados'], observed.gt(0).mean() * 100)
print('OK: referencia fija en test, objetos sin cambios, predicciones, métricas y perfiles.')
print(final_metrics.to_string(index=False))
print(final_test_sizes.to_string())
print(final_test_patterns[final_test_patterns['atributo'].isin(closure_display_columns)].to_string(index=False))
print('Huella antes/después:', final_reference_digest)
'''
    partial.cells.append(check)
    with tempfile.TemporaryDirectory(prefix='creditcard-eda-') as runtime:
        km = KernelManager(kernel_name='python3', transport='ipc', ip=str(Path(runtime) / 'kernel'))
        km.kernel_spec.argv = [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}']
        client = NotebookClient(partial, km=km, timeout=600,
                                skip_cells_with_tag=('skip-execution' if args.include_test_evaluation else 'test-evaluation'),
                                resources={'metadata': {'path': str(root)}})
        try:
            client.execute()
            for output in partial.cells[-1].outputs:
                if output.output_type == 'stream':
                    print(output.text, end='')
        finally:
            km.shutdown_kernel(now=True)
    partial.cells.pop()
    assert any('image/png' in output.get('data', {})
               for cell in partial.cells if cell.cell_type == 'code'
               for output in cell.outputs), 'Faltan los histogramas de entrenamiento'
    assert csv_path.read_bytes() == original_csv
    if args.include_pca:
        for cell_id in ['93c2e7be', 'c77399f5']:
            cell = next(cell for cell in partial.cells if cell.id == cell_id)
            assert any('image/png' in output.get('data', {}) for output in cell.outputs)
            names = {node.id for node in ast.walk(ast.parse(cell.source)) if isinstance(node, ast.Name)}
            assert names.isdisjoint({'df_validation', 'df_test', 'X_validation', 'X_test'})
    if args.save_outputs:
        notebook.cells[:stop] = partial.cells
        nbformat.write(notebook, path)
    else:
        assert path.read_bytes() == original_notebook
    if not args.include_test_evaluation:
        saved_notebook = nbformat.read(path, as_version=4)
        retained_test_cells = [cell for cell in saved_notebook.cells
                               if 'test-evaluation' in cell.metadata.get('tags', [])]
        assert retained_test_cells == original_test_cells, 'Las salidas guardadas de test deben conservarse.'
    if args.include_test_evaluation:
        print('CSV intacto. Comprobación final en test completada sin reajuste ni cambio de configuración.')
    elif args.include_closure:
        print('CSV intacto. Desarrollo y cierre verificados sin reevaluar test; sus salidas se conservan.')
    elif args.include_log_preparation:
        print('CSV intacto. Alternativa log comparada sin cambiar originales ni evaluar test.')
    elif args.include_isolation:
        print('CSV intacto. Rareza exploratoria verificada; sin etiquetas de fraude ni evaluación en test.')
    elif args.include_profiles:
        print('CSV intacto. Perfiles verificados; sin reajuste de modelos en este bloque, anomalías ni test.')
    elif args.include_tsne:
        print('CSV intacto. Mapa t-SNE verificado; sin perfiles nuevos, anomalías ni test.')
    elif args.include_dbscan:
        print('CSV intacto. DBSCAN verificado; sin validación inventada ni evaluación en test.')
    elif args.include_algorithms:
        print('CSV intacto. Ward/GMM y dendrograma verificados; sin DBSCAN ni test.')
    elif args.include_solutions:
        print('CSV intacto. Soluciones de remuestra 21 verificadas; sin test ni otros algoritmos.')
    elif args.include_sensitivity:
        print('CSV intacto. Sensibilidad de preparación verificada; sin test ni otros algoritmos.')
    elif args.include_stability:
        print('CSV intacto. Estabilidad y validación verificadas; sin test ni otros algoritmos.')
    elif args.include_kmeans:
        print('CSV intacto. Comparación K-Means verificada; sin selección final ni evaluación en test.')
    elif args.include_pca:
        print('CSV intacto. PCA y gráficos verificados sin clustering ni evaluación de modelos en test.')
    elif args.include_preparation:
        print('CSV intacto. Preparación verificada sin PCA, clustering ni evaluación de modelos en test.')
    else:
        print('CSV intacto y gráficos generados; no se ha ejecutado escalado, PCA ni clustering.')


if __name__ == '__main__':
    main()
