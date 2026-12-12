from palabras1 import contar_palabras


def test_cuenta_palabras(tmp_path):
    archivo = tmp_path / "palabras.txt"
    archivo.write_text("hola mundo desde\nla UVM", encoding="utf-8")
    assert contar_palabras(archivo) == 5


def test_archivo_vacio(tmp_path):
    archivo = tmp_path / "vacio.txt"
    archivo.write_text("", encoding="utf-8")
    assert contar_palabras(archivo) == 0