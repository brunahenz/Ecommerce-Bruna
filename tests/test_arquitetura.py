import ast
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
DOMINIO = RAIZ / "ecommerce" / "dominio"
APLICACAO = RAIZ / "ecommerce" / "aplicacao"


def arquivos_python(pasta):
    return list(pasta.rglob("*.py"))


def modulos_importados(pasta):
    modulos = []

    for arquivo in arquivos_python(pasta):
        arvore = ast.parse(arquivo.read_text(encoding="utf-8"))

        for no in ast.walk(arvore):
            if isinstance(no, ast.Import):
                for alias in no.names:
                    modulos.append(alias.name)

            elif isinstance(no, ast.ImportFrom):
                if no.module:
                    modulos.append(no.module)

    return modulos


def depende_de(modulos, camada):
    return any(
        modulo == camada or modulo.startswith(camada + ".")
        for modulo in modulos
    )


def test_dominio_nao_depende_de_aplicacao_ou_infraestrutura():
    imports = modulos_importados(DOMINIO)

    assert not depende_de(imports, "ecommerce.aplicacao")
    assert not depende_de(imports, "ecommerce.infraestrutura")


def test_aplicacao_nao_depende_de_infraestrutura():
    imports = modulos_importados(APLICACAO)

    assert not depende_de(imports, "ecommerce.infraestrutura")
