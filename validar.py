"""Confere os pacotes Santa Cruz listados em SHA256SUMS. Requer Python 3.9+."""
import hashlib
import re
import struct
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent
CABINS = {
    "41527": "129h4.scania.touring_23.cabin",
    "41528": "137h6.scania.touring_23.cabin",
    "41529": "121h4.man.lions_24.cabin",
    "41530": "139h6.man.lions_24.cabin",
    "41531": "143d6.volvo.9700_23.cabin",
}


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
    prefix = path.parent.parent.name
    cabin = CABINS[prefix]
    with ZipFile(path) as package:
        broken = package.testzip()
        if broken:
            raise ValueError(f"Erro de CRC em {broken}")
        manifest = package.read("manifest.sii").decode("utf-8-sig")
        title = re.search(r'display_name\s*:\s*"([^"]+)"', manifest)
        if not title or not title[1].startswith(f"Santa Cruz {prefix} "):
            raise ValueError(f"Prefixo incorreto no manifesto de {path.name}")
        if not re.search(r'package_version\s*:\s*"1\.0"', manifest):
            raise ValueError(f"Versão inesperada em {path.name}")
        versions = re.findall(r'compatible_versions\[\]\s*:\s*"([^"]+)"', manifest)
        if set(versions) != {"1.61.*", "1.62.*"}:
            raise ValueError(f"Confira as versões declaradas em {path.name}")
        definitions = [n for n in package.namelist()
                       if n.startswith("def/") and "/paint_job/" in n and n.endswith(".sii")]
        if not definitions:
            raise ValueError("Falta a definição da pintura")
        for name in definitions:
            cabins = re.findall(rb'suitable_for\[\]\s*:\s*"([^"]+\.cabin)"', package.read(name))
            if set(cabins) != {cabin.encode()}:
                raise ValueError(f"Cabine diferente de {cabin} em {name}")
            mask = re.search(rb'paint_job_mask\s*:\s*"/([^"]+)"', package.read(name))
            if not mask:
                raise ValueError(f"Máscara ausente em {name}")
            # O TOBJ usado por esta coleção contém o caminho DDS após 48 bytes.
            texture = package.read(mask[1].decode())[48:].decode().strip("/\x00")
            verify_texture(package.read(texture))


def main():
    entries = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    listed = {}
    for line in entries:
        digest, filename = line.split(maxsplit=1)
        path = Path(filename)
        if path in listed or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError(f"Entrada inválida ou duplicada em SHA256SUMS — {filename}")
        listed[path] = digest
    actual = {p.relative_to(ROOT) for p in ROOT.rglob("*.scs") if p.is_file()}
    if actual != set(listed):
        diff = ", ".join(sorted(map(str, actual.symmetric_difference(listed))))
        raise ValueError(f"Arquivos ausentes ou fora de SHA256SUMS — {diff}")
    if sorted(p.parent.parent.name for p in listed) != sorted(CABINS):
        raise ValueError("É necessário um pacote por prefixo da coleção")
    for path, digest in listed.items():
        verify_package(ROOT / path, digest)
        print(f"OK  {path}  SHA-256, CRC, manifesto, cabine, máscara e textura BC7")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        sys.exit(f"Falha na verificação: {exc}")
