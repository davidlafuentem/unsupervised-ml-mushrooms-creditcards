"""Ejecuta y verifica únicamente el EDA del notebook, sin ejecutar el resto."""

import argparse
import copy
from pathlib import Path
import sys
import tempfile

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--save-outputs", action="store_true",
        help="Guarda las salidas del EDA en el notebook local, sin ejecutar el resto.",
    )
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    path = root / "workshop-clustering-Mushrooms.ipynb"
    notebook = nbformat.read(path, as_version=4)
    stop = next(i for i, cell in enumerate(notebook.cells) if cell.id == "e59ff0e7")
    partial = copy.deepcopy(notebook)
    partial.cells = partial.cells[:stop]
    # Usar el mismo Python que ejecuta esta prueba, no un kernel global antiguo.
    runtime = tempfile.TemporaryDirectory(prefix="mushrooms-eda-")
    km = KernelManager(
        kernel_name="python3", transport="ipc", ip=str(Path(runtime.name) / "kernel")
    )
    km.kernel_spec.argv = [
        sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"
    ]
    client = NotebookClient(
        partial, km=km, timeout=180, resources={"metadata": {"path": str(root)}}
    )
    with client.setup_kernel():
        client.execute()
        check = nbformat.v4.new_code_cell(
            "assert df.shape == (8124, 23)\n"
            "assert df.isna().sum().sum() == 0\n"
            "assert df.duplicated().sum() == 0\n"
            "assert df.eq('?').sum().to_dict()['stalk-root'] == 2480\n"
            "assert df.eq('?').sum().sum() == 2480\n"
            "assert df.columns[df.nunique().eq(1)].tolist() == ['veil-type']\n"
            "assert df['class'].value_counts().to_dict() == {'e': 4208, 'p': 3916}\n"
            "assert set(df.dtypes.astype(str)) == {'object'}\n"
            "assert df.equals(pd.read_csv('data/mushrooms.csv'))\n"
        )
        partial.cells.append(check)
        client.execute_cell(check, len(partial.cells) - 1)
        partial.cells.pop()
    assert any(
        "image/png" in output.get("data", {})
        for cell in partial.cells if cell.cell_type == "code"
        for output in cell.outputs
    ), "No se ha generado el gráfico esperado"
    if args.save_outputs:
        notebook.cells[:stop] = partial.cells
        nbformat.write(notebook, path)
    km.shutdown_kernel(now=True)
    runtime.cleanup()
    print("OK: EDA ejecutado, gráfico generado y 9 comprobaciones superadas.")
    print("No se ha ejecutado la limpieza ni los modelos posteriores.")


if __name__ == "__main__":
    main()
