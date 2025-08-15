import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

def run_notebook(notebook_path):
    """Ejecuta un Jupyter Notebook y guarda los resultados."""
    with open(notebook_path, encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
    
    ep = ExecutePreprocessor(timeout=600, kernel_name='python3')
    ep.preprocess(nb, {'metadata': {'path': './'}})
    
    with open(notebook_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    
    print(f"{notebook_path} ejecutado exitosamente.")

if __name__ == "__main__":
    notebooks = ["Cambio_Estructura_Directorio_Logistico 2024.ipynb", "Cambio_Estructura_Directorio_Logistico 2025.ipynb", "Union_Estructuras_Directorio_Logistico.ipynb"]
    for nb in notebooks:
        run_notebook(nb)