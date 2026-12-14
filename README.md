# QR en cadena

Pasa un archivo de una pantalla a otra sin internet ni cables: una pantalla lo emite como una animación de códigos QR y la otra lo lee con la cámara.

- **Enviar:** elige un archivo o escribe un texto. Se comprime, se parte en bloques y se emite en bucle con un código fuente (LT / fountain code).
- **Recibir:** cámara en vivo, video grabado o fotos. Con algo más de N QR cualesquiera se reconstruye el archivo y se verifica con SHA-256.

## Modos de color

- **Blanco y negro:** un QR por fotograma.
- **Color ×2 / ×3:** dos o tres QR superpuestos en los canales rojo, verde y azul. El receptor aprende en cada imagen los colores que ve la cámara (k-means sobre un histograma de color) y separa los canales, lo que corrige la mezcla de colores propia de cada pantalla y cámara.
- Los datos van en Base45 (modo alfanumérico del QR), así el lector nativo de Chrome (`BarcodeDetector`, disponible en Android) los devuelve sin errores. Si no está, se usa jsQR.

En un banco de pruebas con cámara simulada (mezcla de colores, desenfoque, ruido y croma a media resolución), Color ×3 con densidad media leyó el 100 % de los QR y llevó unos 1680 B por fotograma, frente a 900–1300 B en blanco y negro. Con un teléfono real depende de la luz, la pantalla y la distancia.

Todo se procesa dentro de cada dispositivo: la página no envía datos a ningún servidor.

## Archivos

- `index.html`: la página lista para usar (incluye las librerías, funciona sin internet una vez abierta).
- `src.html`: el código fuente de la página.
- `build.py`: genera `index.html` a partir de `src.html` y `libs/`.
- `libs/`: [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) 1.4.4 (MIT) y [jsQR](https://github.com/cozmo/jsQR) 1.4.0 (Apache-2.0), minificadas. qrcode-generator lleva un cambio de una línea: si se asigna `qr.mask`, usa esa máscara en vez de probar las 8 (genera cada QR unas 8 veces más rápido).
