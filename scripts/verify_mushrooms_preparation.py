"""Verifica los bloques completados de setas, incluida detección de anomalías."""

import argparse
import ast
import copy
from hashlib import sha256
from pathlib import Path
import sys
import tempfile

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--save-outputs', action='store_true',
        help='Guarda las salidas de los bloques verificados en el notebook local.',
    )
    parser.add_argument(
        '--include-pca', action='store_true',
        help='Incluye la proyección PCA 2D y su gráfico, sin Random Forest.',
    )
    parser.add_argument(
        '--include-component-study', action='store_true',
        help='Incluye PCA y Random Forest para comparar componentes con validación interna.',
    )
    parser.add_argument(
        '--include-tsne', action='store_true',
        help='Incluye los bloques anteriores y la visualización t-SNE, sin clustering.',
    )
    parser.add_argument(
        '--include-kmeans', action='store_true',
        help='Contrasta k=3 y k=14, compara k=2 a 16 y comprueba sensibilidad a semillas.',
    )
    parser.add_argument(
        '--include-algorithms', action='store_true',
        help='Incluye comparación de algoritmos, dendrograma y distancias DBSCAN; sin anomalías.',
    )
    parser.add_argument(
        '--include-anomalies', action='store_true',
        help='Incluye los bloques anteriores y el detector Isolation Forest, sin evaluar test.',
    )
    parser.add_argument(
        '--include-test-evaluation', action='store_true',
        help='Ejecuta explícitamente la línea base fija y consulta sus resultados de test.',
    )
    parser.add_argument(
        '--include-overfit', action='store_true',
        help='Incluye diagnóstico de sobreajuste en entrenamiento, sin evaluar test.',
    )
    args = parser.parse_args()
    if args.include_overfit and args.include_test_evaluation:
        parser.error('El diagnóstico se verifica sin volver a evaluar test')
    if args.include_overfit:
        args.include_anomalies = True
    if args.include_test_evaluation:
        args.include_pca = True
    if args.include_anomalies:
        args.include_algorithms = True
    if args.include_algorithms:
        args.include_kmeans = True
    if args.include_kmeans:
        args.include_tsne = True
    if args.include_tsne:
        args.include_component_study = True
    if args.include_component_study:
        args.include_pca = True
    root = Path(__file__).resolve().parents[1]
    path = root / 'workshop-clustering-Mushrooms.ipynb'
    original_csv = (root / 'data/mushrooms.csv').read_bytes()
    notebook = nbformat.read(path, as_version=4)
    stop_id = '9325b26f' if args.include_pca else '43ccfb1e'
    if args.include_test_evaluation:
        stop_id = 'a28217b0'
    if args.include_component_study:
        stop_id = 'a8da29f7'
    if args.include_tsne:
        stop_id = '2063711a'
    if args.include_kmeans:
        stop_id = '42f6d9ae'
    if args.include_algorithms:
        stop_id = '0c446778'
    if args.include_anomalies:
        stop_id = 'mushrooms-rf-overfit-intro'
    if args.include_overfit:
        stop_id = '411b4c84'
    stop = next(i for i, cell in enumerate(notebook.cells) if cell.id == stop_id)
    partial = copy.deepcopy(notebook)
    partial.cells = partial.cells[:stop]
    runtime = tempfile.TemporaryDirectory(prefix='mushrooms-preparation-')
    km = KernelManager(
        kernel_name='python3', transport='ipc', ip=str(Path(runtime.name) / 'kernel')
    )
    km.kernel_spec.argv = [
        sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'
    ]
    client = NotebookClient(
        partial, km=km, timeout=180, resources={'metadata': {'path': str(root)}},
        skip_cells_with_tag=('skip-execution' if args.include_test_evaluation else 'test-evaluation'),
    )
    try:
        with client.setup_kernel():
            client.execute()
            check = nbformat.v4.new_code_cell('''
# Integridad del original y conservación de filas/etiquetas.
assert df.equals(pd.read_csv('data/mushrooms.csv'))
assert df_clean.isna().sum().sum() == 2480
assert df_clean['stalk-root'].isna().sum() == 2480
assert X_raw.shape == (8124, 22)
assert y.value_counts().to_dict() == {'e': 4208, 'p': 3916}
assert y_bin.notna().all() and set(y_bin) == {0, 1}
assert constant_columns == ['veil-type']
assert 'class' not in feature_columns and 'veil-type' not in feature_columns
# Partición original de la plantilla, sin solapamiento ni pérdida.
expected_train, expected_test = train_test_split(
    X_raw, test_size=0.33, random_state=RANDOM_STATE)
assert X_train.index.equals(expected_train.index)
assert X_test.index.equals(expected_test.index)
assert len(X_train) == 5443 and len(X_test) == 2681
assert set(X_train.index).isdisjoint(X_test.index)
assert set(X_train.index) | set(X_test.index) == set(X_raw.index)
assert X_train.index.equals(y_train.index) and X_test.index.equals(y_test.index)
# Una misma representación binaria y sin nulos para ambos conjuntos.
assert X.index.equals(df.index) and X.shape[0] == 8124
assert X_train.columns.equals(X_test.columns)
assert X.shape[1] == len(encoded_columns) == 115
assert not X.isna().any().any() and np.isfinite(X.to_numpy()).all()
assert set(np.unique(X.to_numpy())) == {0.0, 1.0}
assert (X.sum(axis=1) == len(feature_columns)).all()
assert not any(c.startswith(('class_', 'veil-type_')) for c in X.columns)
# Verificar moda y vocabulario contra entrenamiento, no contra test.
imputer = preprocessor.named_steps['imputer']
encoder = preprocessor.named_steps['encoder']
train_imputed = imputer.transform(X_train_raw[feature_columns])
for j, col in enumerate(feature_columns):
    assert imputer.statistics_[j] == X_train_raw[col].mode().iloc[0]
    assert set(encoder.categories_[j]) == set(train_imputed[:, j])
assert imputer.statistics_[feature_columns.index('stalk-root')] == 'b'
# Datos externos inventados: transform no debe aprender de ellos ni fallar.
probe = X_test_raw[feature_columns].iloc[:1].copy()
probe.loc[:, 'stalk-root'] = np.nan
probe.loc[:, 'cap-shape'] = 'categoria_no_vista'
before = imputer.statistics_.copy()
probe_encoded = preprocessor.transform(probe)
assert np.array_equal(before, imputer.statistics_)
assert probe_encoded.shape == (1, X.shape[1])
assert np.isfinite(probe_encoded).all()
assert probe_encoded[0, list(encoded_columns).index('stalk-root_b')] == 1
assert probe_encoded[0, np.char.startswith(encoded_columns.astype(str), 'cap-shape_')].sum() == 0
print('OK: integridad, partición, codificación y ausencia de ajuste con test.')
print(f'X={X.shape}, entrenamiento={X_train.shape}, test={X_test.shape}')
''')
            if args.include_pca:
                check.source += '''
# PCA ajustado con las 5.443 filas de entrenamiento, nunca con test o etiquetas.
assert pca.n_samples_ == len(X_train) == 5443
assert pca.n_features_in_ == 115 and pca.n_components_ == 2
assert np.allclose(pca.mean_, X_train.mean().to_numpy())
assert X_train_pca.shape == (5443, 2)
assert X_train_pca.index.equals(y_train.index)
assert np.isfinite(X_train_pca.to_numpy()).all()
assert np.allclose(X_train_pca, pca.transform(X_train))
assert np.allclose(X_train_pca.mean(), 0, atol=1e-12)
assert np.allclose(pca.components_ @ pca.components_.T, np.eye(2))
total_variance = X_train.var(ddof=1).sum()
assert np.allclose(
    X_train_pca.var(ddof=1).to_numpy() / total_variance,
    pca.explained_variance_ratio_,
)
assert np.allclose(pca_variance.to_numpy(), pca.explained_variance_ratio_ * 100)
assert 0 < pca_variance.sum() < 100
assert pca_variance.iloc[0] >= pca_variance.iloc[1] > 0
print('OK: PCA 2D, índices, centrado, direcciones y varianza de entrenamiento.')
print(f'PC1={pca_variance.iloc[0]:.4f} %, PC2={pca_variance.iloc[1]:.4f} %; '
      f'total={pca_variance.sum():.4f} %')
'''
                if not args.include_component_study and not args.include_test_evaluation:
                    check.source += '''
assert not any(isinstance(value, RandomForestClassifier) for value in list(globals().values()))
'''
            if args.include_component_study:
                check.source += '''
assert len(y_fit) + len(y_val) == len(y_train) == 5443
assert len(y_fit) == 4082 and len(y_val) == 1361
assert set(X_fit_raw.index).isdisjoint(X_val_raw.index)
assert set(X_fit_raw.index) | set(X_val_raw.index) == set(X_train_raw.index)
assert set(X_fit_raw.index).isdisjoint(X_test_raw.index)
assert set(X_val_raw.index).isdisjoint(X_test_raw.index)
assert X_fit_raw.index.equals(y_fit.index) and X_val_raw.index.equals(y_val.index)
assert study_preprocessor is not preprocessor
inner_imputer = study_preprocessor.named_steps['imputer']
for j, col in enumerate(feature_columns):
    assert inner_imputer.statistics_[j] == X_fit_raw[col].mode().iloc[0]
    assert set(study_preprocessor.named_steps['encoder'].categories_[j]) == set(
        inner_imputer.transform(X_fit_raw)[:, j])
assert study_pca.n_samples_ == len(y_fit)
assert np.allclose(study_pca.mean_, X_fit_encoded.mean(axis=0))
assert np.allclose(X_fit_pca, study_pca.transform(X_fit_encoded))
assert np.allclose(X_val_pca, study_pca.transform(X_val_encoded))
assert len(n_features) == len(scores) == len(component_results) > 1
assert n_features == sorted(set(n_features))
assert all(1 <= n <= max_components for n in n_features)
assert all(0 <= score <= 1 for score in scores)
assert np.allclose(component_results['exactitud_validacion_porcentaje'], np.array(scores) * 100)
assert scores[-1] == study_rf.score(X_val_pca[:, :n_features[-1]], y_val)
assert reference_validation_score == study_reference.score(X_val_encoded, y_val)
assert rf_settings == dict(n_estimators=100, random_state=42, n_jobs=-1)
print('OK: estudio de componentes, validación interna sin solapamiento con test.')
print(f'Aprendizaje interno={len(y_fit)}, validación={len(y_val)}; '
      f'referencia sin PCA={reference_validation_score:.4%}')
print(component_results.to_string(index=False))
'''
            if args.include_tsne:
                check.source += '''
assert X_tsne_sample.shape == (2000, 115)
assert X_tsne_sample.equals(X_train.sample(n=2000, random_state=RANDOM_STATE))
assert X_tsne_sample.index.is_unique
assert set(X_tsne_sample.index).issubset(X_train.index)
assert set(X_tsne_sample.index).isdisjoint(X_test.index)
assert y_tsne_sample.equals(y_train.loc[X_tsne_sample.index])
assert tsne_coordinates.index.equals(X_tsne_sample.index)
assert pca_sample_coordinates.equals(X_train_pca.loc[X_tsne_sample.index])
assert tsne_coordinates.shape == (2000, 2)
assert np.isfinite(tsne_coordinates.to_numpy()).all()
assert np.array_equal(tsne_coordinates.to_numpy(), tsne.embedding_)
assert tsne.n_features_in_ == 115 and tsne.n_components == 2
assert tsne.perplexity == 30 and tsne.perplexity < len(X_tsne_sample)
assert tsne.random_state == RANDOM_STATE and tsne.init == 'pca'
assert tsne.metric == 'euclidean' and tsne.learning_rate == 'auto'
assert tsne.max_iter == 1000 and np.isfinite(tsne.kl_divergence_)
assert y_tsne_sample.value_counts().sum() == 2000
print('OK: t-SNE 2D, muestra de entrenamiento, índices y categorías alineadas.')
print(f'Muestra: {y_tsne_sample.value_counts().to_dict()}; '
      f'perplexity={tsne.perplexity}; semilla={tsne.random_state}')
'''
            if args.include_kmeans:
                check.source += '''
assert X_red.shape == (5443, 10) and X_red.index.equals(X_train.index)
assert cluster_pca.n_samples_ == 5443 and cluster_pca.n_features_in_ == 115
assert np.allclose(cluster_pca.mean_, X_train.mean())
assert np.allclose(X_red, cluster_pca.transform(X_train))
assert component_loadings.shape == (10, 115)
assert cluster_comparison.shape[0] == 30 and set(cluster_comparison['k']) == set(range(2, 17))
assert cluster_comparison['silhouette_muestra'].between(-1, 1).all()
assert len(silhouette_positions) == len(set(silhouette_positions)) == 1500
for (representation, k), labels in cluster_assignments.items():
    assert labels.index.equals(y_train.index) and labels.nunique() == k
    model = cluster_models[representation, k]
    assert model.n_init == 20 and model.random_state == 42
    assert np.array_equal(model.labels_, labels.to_numpy())
for representation, counts in cluster_profiles.items():
    assert counts.shape[0] == 3 and counts['total'].sum() == 5443
    assert counts['comestibles_reales'].sum() == y_train.eq('e').sum()
    assert counts['venenosas_reales'].sum() == y_train.eq('p').sum()
    assert counts['porcentaje_venenosas_reales'].between(0, 100).all()
assert len(cluster_stability) == 4
assert cluster_stability['ARI_entre_agrupamientos'].between(-1, 1).all()
assert cluster_diagnostics['ARI_frente_categoria_real'].between(-1, 1).all()
assert cluster_diagnostics['NMI_frente_categoria_real'].between(0, 1).all()
assert cluster_comparison['grupo_menor_filas'].gt(0).all()
for representation, best_k in best_k_by_space.items():
    results = cluster_comparison.query('representacion == @representation')
    assert best_k == int(results.loc[results['silhouette_muestra'].idxmax(), 'k'])
    assert set(extended_summary.query('representacion == @representation')['k']) == {8, 14, best_k}
for (representation, k), counts in extended_profiles.items():
    assert len(counts) == k and counts['total'].sum() == 5443
    assert counts['comestibles_reales'].sum() == y_train.eq('e').sum()
    assert counts['venenosas_reales'].sum() == y_train.eq('p').sum()
    assert counts['total'].gt(0).all()
assert len(extended_stability) == 2 * len(extended_summary)
assert extended_stability['ARI_entre_agrupamientos'].between(-1, 1).all()
assert set(extended_stability['semilla_alternativa']) == {7, 21}
assert extended_summary['filas_categoria_minoritaria'].between(0, len(y_train)).all()
print('OK: K-Means, PCA de entrenamiento, 30 ajustes, perfiles y semillas.')
print(cluster_comparison.to_string(index=False))
for representation, counts in cluster_profiles.items():
    print(representation, '\\n', counts.to_string())
print(cluster_diagnostics.to_string(index=False))
print(cluster_stability.to_string(index=False))
print(extended_summary.to_string(index=False))
print(extended_stability.to_string(index=False))
print('Mejores k probados:', best_k_by_space)
'''
            if args.include_algorithms:
                check.source += '''
assert len(algorithm_comparison) == 4 and len(algorithm_labels) == 4
assert algorithm_comparison['filas_totales'].eq(5443).all()
assert (algorithm_comparison['filas_evaluadas'] + algorithm_comparison['ruido']).eq(5443).all()
assert algorithm_comparison['cobertura_porcentaje'].between(0, 100).all()
assert algorithm_comparison['silhouette'].dropna().between(-1, 1).all()
assert algorithm_comparison['ARI_sin_ruido'].dropna().between(-1, 1).all()
assert algorithm_comparison['NMI_sin_ruido'].dropna().between(0, 1).all()
assert comparison_models['GMM'].converged_
assert comparison_models['GMM'].n_components == comparison_k
assert comparison_models['Aglomerativo Ward'].n_clusters == comparison_k
for name, labels in algorithm_labels.items():
    assert labels.index.equals(X_red.index) and labels.index.equals(y_train.index)
    assert set(labels.index).isdisjoint(X_test.index)
assert np.array_equal(algorithm_labels['K-Means'], cluster_assignments['PCA 10', comparison_k])
assert dendrogram_sample.shape == (500, 10) and ward_linkage.shape == (499, 4)
assert set(dendrogram_sample.index).issubset(X_train.index)
assert ward_linkage[-1, 3] == 500
assert len(dbscan_distance_comparison) == 9
assert len(distance_agreement) == 3
assert distance_agreement['ARI_entre_distancias_onehot'].eq(1).all()
assert dbscan_distance_comparison['filas_totales'].eq(2000).all()
assert dbscan_distance_comparison['radio'].gt(0).all()
assert set(dbscan_distance_comparison['percentil_radio']) == {50, 75, 90}
assert dbscan_distance_comparison['silhouette'].dropna().between(-1, 1).all()
for labels in dbscan_distance_labels.values():
    assert labels.index.equals(X_tsne_sample.index)
    assert set(labels.index).isdisjoint(X_test.index)
assert final_kmeans_labels.equals(algorithm_labels['K-Means'])
# Casos límite de la única función de evaluación.
toy = np.array([[0., 0.], [0., 1.], [3., 0.], [3., 1.]])
toy_reference = np.array([0, 0, 1, 1])
for labels in [np.full(4, -1), np.zeros(4), np.arange(4)]:
    result = evaluar('caso límite', labels, toy, toy_reference)
    assert np.isnan(result['silhouette'])
    assert np.isnan(result['ARI_sin_ruido'])
result = evaluar('con ruido', [-1, 0, 1, 1], toy, toy_reference)
assert result['filas_evaluadas'] == 3 and result['ruido'] == 1
assert result['cobertura_porcentaje'] == 75 and result['ARI_sin_ruido'] == 1
direct = evaluar('directo', toy_reference, toy, toy_reference)
precomputed = evaluar('matriz', toy_reference, toy, toy_reference,
                      distance_matrix=pairwise_distances(toy))
assert np.isclose(direct['silhouette'], precomputed['silhouette'])
assert np.isnan(precomputed['davies_bouldin'])
print('OK: cuatro algoritmos, cobertura, GMM convergente, Ward y nueve ajustes DBSCAN.')
print(algorithm_comparison.to_string(index=False))
print(dbscan_distance_comparison.to_string(index=False))
print(distance_agreement.to_string(index=False))
'''
            if args.include_anomalies:
                check.source += '''
assert anomaly_results.shape == (5443, 3)
assert anomaly_results.index.equals(X_red.index) and anomaly_results.index.equals(y_train.index)
assert set(anomaly_results.index).isdisjoint(X_test.index)
assert set(anomaly_results['senal_anomalia']) == {-1, 1}
assert np.isfinite(anomaly_results.to_numpy()).all()
assert anomaly_model.n_features_in_ == 10 and anomaly_model.max_samples_ == 256
assert len(anomaly_model.estimators_) == anomaly_model.n_estimators == 200
assert anomaly_model.random_state == RANDOM_STATE and anomaly_model.contamination == 0.02
assert np.allclose(anomaly_results['score_samples'], anomaly_model.score_samples(X_red))
assert np.allclose(anomaly_results['decision_function'],
                   anomaly_results['score_samples'] - anomaly_model.offset_)
assert np.array_equal(anomaly_results['senal_anomalia'],
                      np.where(anomaly_results['decision_function'] < 0, -1, 1))
assert abs(anomaly_mask.mean() - anomaly_model.contamination) <= 1 / len(X_red)
assert anomaly_class_summary['atipicas_segun_umbral'].sum() == anomaly_mask.sum()
assert anomaly_class_summary['total_categoria_real'].sum() == len(X_red)
assert anomaly_class_summary['total_categoria_real'].tolist() == [y_train.eq('e').sum(), y_train.eq('p').sum()]
assert np.allclose(anomaly_class_summary['porcentaje_atipicas_dentro_categoria_real'],
                   anomaly_class_summary['atipicas_segun_umbral']
                   / anomaly_class_summary['total_categoria_real'] * 100)
assert anomaly_review.index.equals(anomaly_results.nsmallest(10, 'score_samples').index)
assert anomaly_review['senal_anomalia'].eq(-1).all()
assert anomaly_review['categoria_real_solo_referencia'].equals(
    y_train.loc[anomaly_review.index].rename('categoria_real_solo_referencia'))
print('OK: Isolation Forest, puntuaciones, umbral, índices y recuentos de referencia.')
print(f'Atípicas señaladas: {anomaly_mask.sum()} de {len(anomaly_mask)} ({anomaly_mask.mean():.4%})')
print(anomaly_class_summary.to_string())
'''
            if args.include_overfit:
                check.source += '''
assert BASELINE_RF_SETTINGS == dict(n_estimators=100, random_state=42, n_jobs=1)
assert rf_diagnostic['predictions'].index.equals(y_train.index)
assert rf_diagnostic['assignments'].eq(1).all()
assert set(rf_diagnostic['predictions'].index).isdisjoint(X_test_raw.index)
assert rf_diagnostic['confusion'].to_numpy().sum() == 5443
assert rf_diagnostic['classification']['filas_reales'].tolist() == [2830, 2613]
assert len(rf_diagnostic['folds']) == 5
assert rf_diagnostic['folds']['filas_validacion'].sum() == 5443
assert (rf_diagnostic['folds']['filas_aprendizaje'] + rf_diagnostic['folds']['filas_validacion']).eq(5443).all()
assert rf_diagnostic['folds']['exactitud_aprendizaje_pct'].between(0, 100).all()
assert rf_diagnostic['folds']['exactitud_validacion_pct'].between(0, 100).all()
assert rf_diagnostic['accuracy_percent'] == 100
assert rf_diagnostic['folds']['brecha_aprendizaje_validacion_pp'].eq(0).all()
assert rf_diagnostic['exact_duplicates'] == 0
assert rf_diagnostic['folds']['duplicados_exactos_cruzados'].eq(0).all()
assert rf_diagnostic['target_identical_columns'] == []
assert 0 <= rf_diagnostic['negative_control']['exactitud_etiquetas_desordenadas_pct'] < 100
assert len(rf_diagnostic_provenance) == 3
assert all(len(value) == 64 for value in rf_diagnostic_provenance.values())
print('OK: diagnóstico interno de sobreajuste, cinco divisiones y control negativo; test no evaluado.')
print(rf_diagnostic['folds'].to_string(index=False))
print(rf_diagnostic['classification'].to_string())
print(rf_diagnostic['confusion'].to_string())
print(rf_diagnostic['negative_control'].to_string())
'''
            if args.include_test_evaluation:
                check.source += '''
assert baseline_model.n_estimators == 100 and baseline_model.random_state == 42
assert baseline_model.n_features_in_ == 115
assert np.array_equal(baseline_model.feature_names_in_, X_train.columns)
assert baseline_predictions.index.equals(X_test.index)
assert baseline_predictions.index.equals(y_test.index)
assert len(baseline_predictions) == 2681 and set(baseline_predictions).issubset({'e', 'p'})
assert baseline_confusion.shape == (2, 2) and baseline_confusion.to_numpy().sum() == 2681
assert baseline_confusion.sum(axis=1).tolist() == [y_test.eq('e').sum(), y_test.eq('p').sum()]
assert np.isclose(baseline_accuracy, np.mean(baseline_predictions.to_numpy() == y_test.to_numpy()))
assert 0 <= baseline_accuracy <= 1
assert baseline_dangerous_errors == int((y_test.eq('p') & baseline_predictions.eq('e')).sum())
assert baseline_real_poisonous == y_test.eq('p').sum()
assert baseline_dangerous_rate == baseline_dangerous_errors / baseline_real_poisonous
print('OK: línea base fija, índices, matriz real/predicha y errores de venenosas.')
print(f'Exactitud test={baseline_accuracy:.4%}; venenosas reales predichas como comestibles: '
      f'{baseline_dangerous_errors}/{baseline_real_poisonous}')
print(baseline_confusion.to_string())
'''
            else:
                check.source += "\nassert 'baseline_model' not in globals(), 'La evaluación de test debe ser explícita'\n"
            partial.cells.append(check)
            client.execute_cell(check, len(partial.cells) - 1)
            for output in check.outputs:
                if output.output_type == 'stream':
                    print(output.text, end='')
            partial.cells.pop()
    finally:
        km.shutdown_kernel(now=True)
        runtime.cleanup()
    assert (root / 'data/mushrooms.csv').read_bytes() == original_csv
    baseline_cell = next(cell for cell in notebook.cells if cell.id == '1e29414d')
    assert 'test-evaluation' in baseline_cell.metadata.get('tags', [])
    if args.include_test_evaluation:
        tree = ast.parse(baseline_cell.source)
        fits = [node for node in ast.walk(tree)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == 'fit']
        assert len(fits) == 1 and [arg.id for arg in fits[0].args] == ['X_train', 'y_train']
    elif any(cell.id == baseline_cell.id for cell in partial.cells):
        skipped = next(cell for cell in partial.cells if cell.id == baseline_cell.id)
        assert skipped.source == baseline_cell.source and skipped.outputs == baseline_cell.outputs
    if args.include_pca:
        pca_cell = next(cell for cell in partial.cells if cell.id == 'd0119778')
        assert any('image/png' in output.get('data', {}) for output in pca_cell.outputs)
    if args.include_component_study:
        study_cell = next(cell for cell in partial.cells if cell.id == 'fc03c378')
        assert any('image/png' in output.get('data', {}) for output in study_cell.outputs)
        names = {node.id for node in ast.walk(ast.parse(study_cell.source)) if isinstance(node, ast.Name)}
        assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean'})
    if args.include_tsne:
        tsne_cell = next(cell for cell in partial.cells if cell.id == '1f4ac6c6')
        assert any('image/png' in output.get('data', {}) for output in tsne_cell.outputs)
        tree = ast.parse(tsne_cell.source)
        names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
        assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean'})
        fits = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == 'fit_transform'
        ]
        assert len(fits) == 1 and len(fits[0].args) == 1
        assert isinstance(fits[0].args[0], ast.Name) and fits[0].args[0].id == 'X_tsne_sample'
    if args.include_kmeans:
        for cell_id in ['5caa4af3', 'b15212b4', '6b66c017', 'mushrooms-kmeans-extended']:
            cell = next(cell for cell in partial.cells if cell.id == cell_id)
            names = {node.id for node in ast.walk(ast.parse(cell.source)) if isinstance(node, ast.Name)}
            assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean'})
            if cell_id != '5caa4af3':
                assert any('image/png' in output.get('data', {}) for output in cell.outputs)
    if args.include_algorithms:
        for cell_id in ['7b1bb395', 'b607e781', '7f6db5c5', '8004ed3e']:
            cell = next(cell for cell in partial.cells if cell.id == cell_id)
            names = {node.id for node in ast.walk(ast.parse(cell.source)) if isinstance(node, ast.Name)}
            assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean'})
            if cell_id in {'b607e781', '8004ed3e'}:
                assert any('image/png' in output.get('data', {}) for output in cell.outputs)
    if args.include_anomalies:
        cell = next(cell for cell in partial.cells if cell.id == 'fc25cdf7')
        tree = ast.parse(cell.source)
        names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
        assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean'})
        fits = [node for node in ast.walk(tree)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == 'fit']
        assert len(fits) == 1 and len(fits[0].args) == 1
        assert isinstance(fits[0].args[0], ast.Name) and fits[0].args[0].id == 'X_red'
        assert any('image/png' in output.get('data', {}) for output in cell.outputs)
    if args.include_overfit:
        for cell_id in ['mushrooms-rf-overfit', 'mushrooms-rf-overfit-plots', 'mushrooms-rf-overfit-provenance']:
            cell = next(cell for cell in partial.cells if cell.id == cell_id)
            names = {node.id for node in ast.walk(ast.parse(cell.source)) if isinstance(node, ast.Name)}
            assert names.isdisjoint({'X_test', 'y_test', 'X_test_raw', 'X', 'y', 'df', 'df_clean', 'baseline_model'})
        provenance_cell = next(cell for cell in partial.cells if cell.id == 'mushrooms-rf-overfit-provenance')
        digest = sha256((root / 'scripts/mushroom_validation.py').read_bytes()).hexdigest()
        assert any(digest in str(output) for output in provenance_cell.outputs), 'La huella debe mostrarse completa'
        plot_cell = next(cell for cell in partial.cells if cell.id == 'mushrooms-rf-overfit-plots')
        assert any('image/png' in output.get('data', {}) for output in plot_cell.outputs)
    if args.save_outputs:
        notebook.cells[:stop] = partial.cells
        nbformat.write(notebook, path)
    if args.include_test_evaluation:
        print('CSV intacto. Evaluación explícita de la línea base en test verificada; sin reajustar configuración.')
    elif args.include_overfit:
        print('CSV intacto. Diagnóstico de Random Forest verificado sin nueva evaluación de test.')
    elif args.include_anomalies:
        print('CSV intacto. Isolation Forest y bloques previos verificados; sin evaluar test.')
    elif args.include_algorithms:
        print('CSV intacto. Comparación de algoritmos verificada; sin evaluar test ni ejecutar anomalías.')
    elif args.include_kmeans:
        print('CSV intacto. Hipótesis k=3 contrastada; sin evaluar test ni ejecutar otros algoritmos.')
    elif args.include_tsne:
        print('CSV intacto. t-SNE y bloques anteriores verificados; sin evaluar test ni ejecutar clustering.')
    elif args.include_component_study:
        print('CSV intacto. Estudio interno verificado; sin evaluación en test ni clustering.')
    elif args.include_pca:
        print('CSV original intacto. PCA y gráfico verificados; sin clasificadores ni clustering.')
    else:
        print('CSV original intacto. No se han ejecutado PCA ni modelos.')


if __name__ == '__main__':
    main()
