from pathlib import Path
import json

# ============================================================
# GENERACIÓN DEL MANIFEST DE DATOS CLIMÁTICOS
# Dengue Data Integration Platform
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

CLIMATE_DIR = BASE_DIR / "data" / "Clima" / "2025"

# Verificar que exista la carpeta climática
if not CLIMATE_DIR.exists():
    raise FileNotFoundError(
        f"No se encontró la carpeta: {CLIMATE_DIR}"
    )

# Buscar archivos JSON mensuales y semanales
paths = sorted(
    p.relative_to(CLIMATE_DIR).as_posix()
    for folder in ("monthly", "weekly")
    for p in (CLIMATE_DIR / folder).rglob("*.json")
)

if not paths:
    raise SystemExit("No se encontraron archivos JSON climáticos.")

# Generar manifest.json
output_file = CLIMATE_DIR / "manifest.json"

output_file.write_text(
    json.dumps(paths, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

# Resumen
print("=" * 60)
print("MANIFEST CLIMÁTICO GENERADO CORRECTAMENTE")
print("=" * 60)
print(f"Total de archivos JSON: {len(paths)}")
print(f"Archivo generado: {output_file}")
print("=" * 60)