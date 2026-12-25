"""Arma el enlace que abre la app de Nuvora con un conteo de inventario ya lleno.

Uso: python3 herramientas/enlace_conteo.py conteo.json [URL_DE_LA_APP]

conteo.json: {"id": "conteo-AAAA-MM-DD", "f": "AAAA-MM-DD", "it": [
  {"m": "Poliol", "u": "kg", "c": 420, "v": 9000},                      # material; v = costo (opcional)
  {"m": "Parrilla 140", "u": "un.", "c": 34, "k": "par|1.40"},          # producto; k = clave de movInventario
  {"m": "Goma", "u": "un.", "c": "", "n": "nota", "d": 1}               # d = 1: queda por confirmar
]}
"s": 1 en un material = si en la app hay uno de nombre parecido, es el mismo.
"a": 1 en un material = es otro aunque haya uno de nombre parecido.
El "id" evita cargar dos veces el mismo renglón: no cambiar ni el id ni el orden de los renglones.
"""
import base64, json, sys

URL_APP = "https://juanesteban201723-boop.github.io/nuvora-app/"

def enlace(conteo, url=URL_APP):
    datos = json.dumps(conteo, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return url + "#conteo=" + base64.urlsafe_b64encode(datos).decode().rstrip("=")

if __name__ == "__main__":
    print(enlace(json.load(open(sys.argv[1], encoding="utf-8")), *sys.argv[2:3]))
