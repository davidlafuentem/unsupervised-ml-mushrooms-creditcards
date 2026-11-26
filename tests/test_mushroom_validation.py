"""Pruebas del diagnóstico con datos sintéticos, nunca con el test del estudio."""

from pathlib import Path
import subprocess
import sys
import unittest

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from scripts.mushroom_validation import diagnose_random_forest


class RandomForestDiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.features = pd.DataFrame({
            'odor': ['a', 'b'] * 20,
            'shape': ['flat', 'round', 'cone', 'flat'] * 10,
            'code': [str(i) for i in range(40)],
        }, index=range(100, 140))
        self.target = pd.Series(['e', 'p'] * 20, index=self.features.index)
        self.preprocessor = Pipeline([
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=False)),
        ])
        self.settings = dict(n_estimators=5, random_state=42, n_jobs=1)

    def diagnose(self, **kwargs):
        return diagnose_random_forest(self.features, self.target, self.preprocessor,
                                      self.settings, **kwargs)

    def test_each_row_has_one_out_of_fit_prediction(self):
        result = self.diagnose()
        self.assertTrue(result['assignments'].eq(1).all())
        self.assertTrue(result['predictions'].index.equals(self.target.index))
        self.assertEqual(len(result['folds']), 5)
        self.assertTrue(result['folds']['filas_validacion'].eq(8).all())
        self.assertTrue(result['folds']['filas_aprendizaje'].eq(32).all())
        self.assertEqual(result['confusion'].to_numpy().sum(), 40)

    def test_counts_and_metric_denominators(self):
        result = self.diagnose()
        expected = result['predictions'].eq(self.target).mean() * 100
        self.assertEqual(result['accuracy_percent'], expected)
        self.assertEqual(result['classification']['filas_reales'].tolist(), [20, 20])
        self.assertTrue(result['classification']['precision_porcentaje'].between(0, 100).all())
        self.assertTrue(result['classification']['recall_porcentaje'].between(0, 100).all())

    def test_preprocessor_templates_and_data_are_not_modified(self):
        self.preprocessor.fit(self.features)
        before = self.preprocessor.named_steps['imputer'].statistics_.copy()
        features_before, target_before = self.features.copy(), self.target.copy()
        self.diagnose()
        self.assertTrue(np.array_equal(before, self.preprocessor.named_steps['imputer'].statistics_))
        pd.testing.assert_frame_equal(features_before, self.features)
        pd.testing.assert_series_equal(target_before, self.target)

    def test_duplicate_audit_detects_copied_rows(self):
        for position in range(1, 10):
            self.features.iloc[position] = self.features.iloc[0]
        result = self.diagnose()
        self.assertEqual(result['exact_duplicates'], 9)
        self.assertGreater(result['folds']['duplicados_exactos_cruzados'].sum(), 0)

    def test_target_cannot_enter_attributes(self):
        self.features['class'] = self.target
        with self.assertRaises(ValueError):
            self.diagnose()

    def test_label_alias_is_reported(self):
        self.features['alias'] = self.target
        self.assertIn('alias', self.diagnose()['target_identical_columns'])

    def test_unaligned_rows_fail(self):
        self.target = self.target.iloc[::-1]
        with self.assertRaises(ValueError):
            self.diagnose()

    def test_insufficient_class_rows_fail(self):
        with self.assertRaises(ValueError):
            self.diagnose(n_splits=21)

    def test_control_negative_is_explicit_and_finite(self):
        control = self.diagnose()['negative_control']
        self.assertEqual(control['filas_validacion_control'], 8)
        self.assertTrue(control.drop('filas_validacion_control').between(0, 100).all())

    def test_same_seed_reproduces_diagnostic(self):
        first, second = self.diagnose(), self.diagnose()
        pd.testing.assert_frame_equal(first['folds'], second['folds'])
        pd.testing.assert_series_equal(first['negative_control'], second['negative_control'])

    def test_verifier_cannot_combine_diagnostic_and_test_evaluation(self):
        root = Path(__file__).resolve().parents[1]
        process = subprocess.run(
            [sys.executable, str(root / 'scripts/verify_mushrooms_preparation.py'),
             '--include-overfit', '--include-test-evaluation'],
            cwd=root, capture_output=True, text=True, check=False)
        self.assertEqual(process.returncode, 2)
        self.assertIn('sin volver a evaluar test', process.stderr)


if __name__ == '__main__':
    unittest.main()
