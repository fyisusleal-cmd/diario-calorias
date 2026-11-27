# Compilación y versiones

Volver a [[Inicio]].

## Flujo (`.github/workflows/build-apk.yml`)
Cada push a `main` compila el APK y crea la versión `v1.0.N`, con `N = run_number`.
1. `npm install` y `npm run web` (copia ZXing a `www/vendor`, que está en `.gitignore`).
2. Reemplaza `__BUILD__` por `N` en `www/index.html`.
3. `npx cap add android`, y con `sed` fija `versionCode = N` y `versionName = 1.0.N` en `android/app/build.gradle`.
4. Parcha el manifiesto: permisos `CAMERA` y `POST_NOTIFICATIONS`.
5. Copia `icon/res` sobre `android/app/src/main/res` (ícono propio).
6. `scripts/fijar-firma.py` agrega a `android/app/build.gradle` un `signingConfigs.debug` que apunta a `signing/debug.keystore`, y corre `assembleDebug`.
7. **Verifica** que la firma del APK (SHA256) sea igual a la de `signing/debug.keystore`. Si no coincide, el flujo falla y no se publica nada.
8. Publica `diario-calorias.apk` en Releases.

La carpeta `android/` no se guarda en el repo: se genera en cada compilación.

## Reglas que no se rompen
- **No cambiar `signing/debug.keystore`.** Con otra llave Android no actualiza encima y el usuario pierde sus datos.
- **Historia:** las versiones 1.0.1 a 1.0.8 se firmaron cada una con una llave distinta (copiar el keystore a `~/.android` no funcionó en el ejecutor) y no se podían instalar una encima de otra ("conflicto con un paquete"). Desde la 1.0.9 la firma es fija y se verifica. Quien tenga una versión anterior debe desinstalar una vez (guardando antes un respaldo).
- No quitar `__BUILD__` de `www/index.html` ni cambiar el formato de la etiqueta `v1.0.N`: el aviso de actualización lee ese número.
- Capacitor fijado en la versión 6 (Java 17). Plugins: filesystem, share, local-notifications, browser.
- Un cambio solo de documentos no debería publicar versión. El flujo ignora `docs/` y los `.md`, y se puede usar `[skip ci]` en el mensaje.

## Aviso de actualización
`checkUpdate()` consulta `https://api.github.com/repos/fyisusleal-cmd/diario-calorias/releases/latest`. Compara el último número de la etiqueta con `APP_BUILD`. El repo debe seguir siendo **público**. Descargar abre el APK con el plugin Browser; Android siempre pide confirmar la instalación.

## Probar
- En el navegador: `npm run web` y abrir `www/index.html` con Playwright. La cámara se prueba con `--use-fake-device-for-media-stream`.
- En el teléfono: solo se prueba instalando el APK. Lo no verificado en teléfono real: recordatorios, compartir el respaldo, descarga de la actualización.

## Con GitHub
- `gh release list` falla (GraphQL no está disponible). Usar `gh api repos/fyisusleal-cmd/diario-calorias/releases/latest`.
- Subir con `git push -c push.negotiate=true origin main`.
