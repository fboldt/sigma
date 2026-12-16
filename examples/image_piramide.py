import sys
from pathlib import Path

# Sobe um nível para o diretório principal do projeto e adiciona ao path
project_dir = str(Path(__file__).resolve().parent.parent)
sys.path.append(project_dir)

from utils.piramide import gerar_copia_com_piramides
from utils.example_inputs import require_files

USAGE_COMMAND = 'python run.py example_piramide "./caminho/para/imagem.tif"'

def run(caminho_imagem_original=None):
    if caminho_imagem_original is None:
        print("Informe o caminho da imagem TIFF.")
        print(f"Exemplo: {USAGE_COMMAND}")
        return

    caminho_imagem_original = Path(caminho_imagem_original).expanduser()
    try:
        return example_piramide(caminho_imagem_original)
    except FileNotFoundError as erro:
        print(erro)
        print(f"Exemplo de execução: {USAGE_COMMAND}")

def example_piramide(caminho_imagem_original):
    # O caminho pode ser relativo à pasta atual ou absoluto.
    caminho_imagem_original = Path(caminho_imagem_original).expanduser()
    require_files("example_piramide", [caminho_imagem_original])

    # Gerar a cópia com pirâmides
    caminho_imagem_com_piramides = gerar_copia_com_piramides(str(caminho_imagem_original)) #pode adicionar os fatores de pirâmides como segundo argumento, ex: [2, 4, 8]

    if caminho_imagem_com_piramides:
        print(f"Pirâmides geradas com sucesso! Novo arquivo: {caminho_imagem_com_piramides}")
    else:
        print("Ocorreu um erro ao gerar as pirâmides.")
