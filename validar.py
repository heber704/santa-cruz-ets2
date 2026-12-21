"""Confere os pacotes Santa Cruz listados em SHA256SUMS. Requer Python 3.9+."""
import hashlib
from io import BytesIO
import re
import struct
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent


def verify_texture(data):
    """Verifica o cabeçalho DDS DX10 e o tamanho de todos os níveis BC7."""
    if len(data) < 148 or data[:4] != b"DDS " or data[84:88] != b"DX10":
        raise ValueError("Cabeçalho DDS DX10 inválido")
    height, width = struct.unpack_from("<II", data, 12)
    levels = struct.unpack_from("<I", data, 28)[0]
    fmt = struct.unpack_from("<I", data, 128)[0]
    if (width, height, levels, fmt) != (4096, 2048, 13, 99):
        raise ValueError("Esperado BC7 sRGB, 4096 × 2048 e 13 níveis")
    expected = 148
    for _ in range(levels):
        expected += ((width + 3) // 4) * ((height + 3) // 4) * 16
        width, height = max(1, width // 2), max(1, height // 2)
    if len(data) != expected:
        raise ValueError("Tamanho incorreto dos dados de textura")


def verify_package(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"{path.name} diverge do SHA-256 publicado")
    source = path
    if path.suffix == ".zip":
        with ZipFile(path) as bundle:
            if bundle.testzip():
                raise ValueError("Erro de CRC no ZIP")
            bundle.getinfo("gerar.py")
            source = BytesIO(bundle.read("Base_41527.dat"))
    with ZipFile(source) as package:
        broken = package.testzip()
        if broken:
            raise ValueError(f"Erro de CRC em {broken}")
        package.getinfo("manifest.sii")
        definitions = [n for n in package.namelist()
                       if n.startswith("def/") and "/paint_job/" in n and n.endswith(".sii")]
        if not definitions:
            raise ValueError("Falta a definição da pintura")
        for name in definitions:
            mask = re.search(rb'paint_job_mask\s*:\s*"/([^"]+)"', package.read(name))
            if not mask:
                raise ValueError(f"Máscara ausente em {name}")
            # O TOBJ usado por esta coleção contém o caminho DDS após 48 bytes.
            texture = package.read(mask[1].decode())[48:].decode().strip("/\x00")
            verify_texture(package.read(texture))


def main():
    entries = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if not entries:
        raise ValueError("Lista de arquivos vazia")
    for line in entries:
        digest, filename = line.split(maxsplit=1)
        verify_package(ROOT / filename, digest)
        print(f"OK  {filename}  SHA-256, CRC, máscara e textura BC7")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        sys.exit(f"Falha na verificação: {exc}")
