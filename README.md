# Diario de Calorías

App personal para registrar comidas, calorías, macros, agua y peso. Funciona sin cuenta y guarda los datos en el teléfono.

- Escáner de códigos de barras con la cámara en vivo (o con una foto) y búsqueda en Open Food Facts.
- Alimentos propios guardados con su código.
- Respaldo de datos en texto desde la pestaña Perfil.

## Instalar en Android

1. Abre la sección **Releases** de este repositorio.
2. Descarga `diario-calorias.apk` de la versión más reciente.
3. Ábrelo y permite instalar apps de fuera de la tienda cuando Android lo pida.

Cada cambio que llega a `main` compila una versión nueva con GitHub Actions. Las versiones nuevas se instalan encima de la anterior sin perder datos.

## Estructura

- `www/index.html`: toda la app.
- `capacitor.config.json`: configuración para empaquetarla como app Android.
- `.github/workflows/build-apk.yml`: compila el APK y crea la versión.
- `signing/debug.keystore`: llave de firma fija (es la llave de depuración estándar de Android) para que las actualizaciones se instalen encima.
