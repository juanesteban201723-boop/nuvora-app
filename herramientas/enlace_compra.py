"""Arma el enlace que abre la app de Nuvora con una compra ya llena.

Uso:
  python3 herramientas/enlace_compra.py compra.json [URL_DE_LA_APP]

compra.json:
{
  "p": "Proveedor",            # nombre del proveedor
  "f": "2026-12-08",           # fecha de la factura (AAAA-MM-DD)
  "fp": "efectivo",            # "efectivo" (contado) o "credito" (fiado)
  "o": "Factura 1234",         # observaciones (opcional)
  "it": [                      # una línea por material
    {"m": "Poliol", "u": "kg", "c": 200, "v": 8500}   # material, unidad, cantidad, costo unitario
  ]
}
"""
import base64, json, sys

URL_APP = "https://juanesteban201723-boop.github.io/nuvora-app/"

def enlace(compra, url=URL_APP):
    datos = json.dumps(compra, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return url + "#compra=" + base64.urlsafe_b64encode(datos).decode().rstrip("=")

if __name__ == "__main__":
    compra = json.load(open(sys.argv[1], encoding="utf-8"))
    print(enlace(compra, sys.argv[2] if len(sys.argv) > 2 else URL_APP))
