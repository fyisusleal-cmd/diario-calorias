"""Hace que el APK se firme siempre con signing/debug.keystore.
Se ejecuta desde la raíz del repo, después de `npx cap add android`."""
import re, sys

ruta = 'android/app/build.gradle'
s = open(ruta).read()
if 'signing/debug.keystore' in s:
    sys.exit(0)
bloque = """    signingConfigs {
        debug {
            storeFile rootProject.file('../signing/debug.keystore')
            storePassword 'android'
            keyAlias 'androiddebugkey'
            keyPassword 'android'
        }
    }
"""
s, n = re.subn(r'^android \{\n', lambda m: m.group(0) + bloque, s, count=1, flags=re.M)
if n != 1:
    sys.exit('No encontré el bloque android { en build.gradle')
open(ruta, 'w').write(s)
print('Firma fija configurada')
