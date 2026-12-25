# nuvora-app

App de Nuvora Comfort S.A.S.: ventas, abonos, compras, cuentas, inventario e informe del mes.
Todo está en `index.html` y los datos viven en Firebase (Firestore).

- **Inventario** = lo que había + compras o fabricación − lo usado y vendido ± conteos (`movInventario`).
- **Lo que deben** = ventas fiadas − abonos (`saldoVentaA`).
- **Informe del mes** = `datosInforme(mes)`; de ahí salen la pantalla, el PDF y el Excel.
- Los conteos se guardan en `settings/config.ajustesInventario`; no se cambia ninguna compra ni venta.
