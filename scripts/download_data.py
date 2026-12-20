
from pathlib import Path
import kagglehub
import json
from datetime import datetime, timezone

# Diretório raiz do projeto
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Diretório dos dados originais
RAW_DIR = PROJECT_DIR / "data" / "raw"

# Identificação do dataset
DATASET_HANDLE = "olistbr/brazilian-ecommerce"


def download_dataset():
    """Baixa o dataset completo da Olist."""

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print("Iniciando download do dataset Olist...")

    dataset_path = kagglehub.dataset_download(
        DATASET_HANDLE,
        output_dir=str(RAW_DIR)
    )

    dataset_path = Path(dataset_path)

    print(f"\nDownload concluído: {dataset_path}")

    # Registrar arquivos encontrados
    files = [
        {
            "filename": file.name,
            "size_bytes": file.stat().st_size
        }
        for file in sorted(dataset_path.rglob("*"))
        if file.is_file()
    ]

    manifest = {
        "dataset": DATASET_HANDLE,
        "source": f"https://www.kaggle.com/datasets/{DATASET_HANDLE}",
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "files": files
    }

    manifest_path = RAW_DIR / "manifest.json"

    manifest_path.write_text(
        json.dumps(manifest, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Manifesto salvo em: {manifest_path}")
    print(f"Quantidade de arquivos: {len(files)}")

    return dataset_path


if __name__ == "__main__":
    download_dataset()
