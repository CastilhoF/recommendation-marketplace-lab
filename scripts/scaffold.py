#!/usr/bin/env python3
"""Cria somente estrutura ausente; sem downloads, instalação ou sobrescrita."""
import argparse
import json
from pathlib import Path, PurePosixPath
import sys


ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "scripts" / "scaffolds"


def safe_path(root, relative):
    """Recusa traversal e symlinks em qualquer componente gerenciado."""
    root = Path(root)
    if root.is_symlink() or root.resolve() != root.absolute():
        raise ValueError("Raiz não canônica ou com symlink")
    relative = PurePosixPath(relative)
    if relative.is_absolute() or not relative.parts or any(
        part in {".", ".."} for part in relative.parts
    ) or "\\" in str(relative):
        raise ValueError(f"Caminho relativo inválido: {relative}")
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Symlink não permitido: {relative}")
    return current


def load_catalog(template_root=TEMPLATES):
    template_root = Path(template_root)
    catalog = json.loads((template_root / "catalog.json").read_text(encoding="utf-8"))
    if catalog.get("schemaVersion") != 1:
        raise ValueError("Versão do catálogo não suportada")
    return catalog


def build_plan(root, catalog, names, template_root=TEMPLATES):
    """Valida todo o plano antes de produzir efeitos no filesystem."""
    plan = {}
    root = Path(root)
    for name in names:
        if name not in catalog["apps"] or "/" in name or "\\" in name or name in {".", ".."}:
            raise ValueError(f"Aplicação desconhecida: {name}")
        profile = catalog["apps"][name]
        if profile not in catalog["profiles"]:
            raise ValueError(f"Perfil desconhecido: {profile}")
        safe_path(root, f"apps/{name}")
        for directory in catalog["profiles"][profile]["directories"]:
            # Validar o trecho isolado antes de compor o destino.
            safe_path(root, directory)
            relative = f"apps/{name}/{directory}/.gitkeep"
            plan[relative] = ""
        for filename in ("README.md", "AGENTS.md"):
            template = safe_path(Path(template_root), f"{profile}/{filename}.template")
            body = template.read_text(encoding="utf-8").replace("{{app_name}}", name)
            if "{{" in body:
                raise ValueError(f"Placeholder não resolvido: {filename}")
            plan[f"apps/{name}/{filename}"] = body
    for relative in plan:
        target = safe_path(root, relative)
        if target.exists() and not target.is_file():
            raise ValueError(f"Arquivo esperado: {relative}")
        for parent in target.parents:
            if parent == root:
                break
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"Diretório esperado: {relative}")
    return plan


def missing_files(root, plan):
    return [relative for relative in plan if not safe_path(root, relative).is_file()]


def apply_plan(root, plan):
    """Revalida e usa criação exclusiva; nunca substitui conteúdo existente."""
    created = []
    for relative, body in plan.items():
        target = safe_path(root, relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        target = safe_path(root, relative)
        try:
            with target.open("x", encoding="utf-8") as stream:
                stream.write(body)
        except FileExistsError:
            if not target.is_file() or target.is_symlink():
                raise ValueError(f"Destino incompatível: {relative}")
        else:
            created.append(relative)
    return created


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--all", action="store_true", help="Selecionar as oito aplicações")
    selector.add_argument("--app", choices=list(load_catalog()["apps"]))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Criar somente arquivos ausentes")
    mode.add_argument("--check", action="store_true", help="Verificar estrutura, sem editar")
    mode.add_argument("--dry-run", action="store_true", help="Mostrar plano (padrão)")
    args = parser.parse_args(argv)
    catalog = load_catalog()
    names = list(catalog["apps"]) if args.all else [args.app]
    plan = build_plan(ROOT, catalog, names)
    missing = missing_files(ROOT, plan)
    if args.check:
        for relative in missing:
            print(f"AUSENTE {relative}")
        print(f"{len(plan) - len(missing)}/{len(plan)} arquivos estruturais presentes.")
        return 1 if missing else 0
    if args.apply:
        created = apply_plan(ROOT, plan)
        print(f"{len(created)} criados; {len(plan) - len(created)} preservados.")
    else:
        for relative in missing:
            print(f"CRIAR {relative}")
        print(f"Simulação: {len(missing)} ausentes; {len(plan) - len(missing)} preservados.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        sys.exit(2)
