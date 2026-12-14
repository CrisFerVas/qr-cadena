# QR en cadena

Pasa un archivo de una pantalla a otra sin internet ni cables: una pantalla lo emite como una animación de códigos QR y la otra lo lee con la cámara.

- **Enviar:** elige un archivo o escribe un texto. Se comprime, se parte en bloques y se emite en bucle con un código fuente (LT / fountain code).
- **Recibir:** cámara en vivo, video grabado o fotos. Con algo más de N QR cualesquiera se reconstruye el archivo y se verifica con SHA-256.

Todo se procesa dentro de cada dispositivo: la página no envía datos a ningún servidor.

## Archivos

- `index.html`: la página lista para usar (incluye las librerías, funciona sin internet una vez abierta).
- `src.html`: el código fuente de la página.
- `build.py`: genera `index.html` a partir de `src.html` y `libs/`.
- `libs/`: [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) 1.4.4 (MIT) y [jsQR](https://github.com/cozmo/jsQR) 1.4.0 (Apache-2.0), minificadas.
