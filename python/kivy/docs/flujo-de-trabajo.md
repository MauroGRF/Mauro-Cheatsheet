# Del builder visual al APK Android

> El flujo es: **diseñar la interfaz con el builder HTML → conectar la lógica en Python → probar en escritorio → compilar en GitHub Actions**. El builder genera código Kivy, no una página web para ejecutar dentro de Android.

Esta guía usa [base/](../base/) como aplicación de referencia. Para entender cómo conectar botones, campos y métodos, consulta [eventos en KV y Python](eventos-kv-python.md).

## 1. Diseñar la interfaz en el navegador

Ingresa a [https://sites.google.com/view/kivy-builder](https://sites.google.com/view/kivy-builder) o abre [kivy_studio_builder.html](../tools/kivy_studio_builder.html) con tu navegador. No necesitas iniciar Kivy para diseñar allí. El HTML carga Tailwind, iconos y fuentes desde servicios externos: no debes asumir que funciona completamente sin conexión.

1. Elige un tamaño de vista, por ejemplo **Mobile (360×640)**.
2. Agrega pantallas con **+ Screen** y organiza sus widgets desde la paleta y la jerarquía.
3. Usa contenedores como `BoxLayout` o `GridLayout` y ajusta sus propiedades en el inspector.
4. Asigna `id` a los widgets que después necesitarás consultar desde Python.
5. Revisa los nombres de las pantallas; los usarás al programar la navegación.

El lienzo del navegador es una aproximación visual, no una ejecución de tu aplicación Python. Que un botón aparezca en la vista no significa que ya tenga lógica o navegación.

## 2. Guardar el diseño y exportar el código

Hay dos tipos de exportación, con propósitos distintos:

| Acción | Resultado | Para qué sirve |
| --- | --- | --- |
| **Exportar proyecto JSON** | `kivy_studio_project.json` con pantallas y tamaño de vista | Reabrir el diseño en el builder. |
| **Importar proyecto JSON** | Reemplaza las pantallas en memoria y carga el tamaño de vista si está presente | Continuar un diseño guardado; guarda antes el diseño actual. |
| **Código KV / PY → design.kv → Descargar** | `design.kv` | Reglas de interfaz, widgets y propiedades. |
| **Código KV / PY → main.py → Descargar** | `main.py` | Esqueleto Python con clases de pantalla y `KivyGeneratedApp`. |
| **Copiar**, en el panel de código | Código de la pestaña activa al portapapeles | Integrarlo manualmente en tu editor. |

**Descargar y Copiar actúan solo sobre la pestaña activa**: cambia de pestaña para obtener ambos archivos. No descargan un proyecto completo con assets, configuración Android y workflows.

La opción **Exportar con ScreenManager (Todas las ventanas)** viene marcada: incluye todas las pantallas y un `RootScreenManager`. Si la desmarcas, exportas únicamente la pantalla activa y el Python arranca esa pantalla directamente.

El JSON no importa archivos `.py` o `.kv` ni recupera la lógica que añadiste a mano. El generador crea clases de pantalla con `pass` y no serializa tus eventos personalizados en KV. Conserva tanto el JSON del diseño como el código final de la aplicación.

## 3. Integrar la interfaz y escribir la lógica en Python

En la plantilla [base/](../base/), cada archivo tiene una responsabilidad:

| Archivo | Responsabilidad |
| --- | --- |
| [design.kv](../base/design.kv) | Interfaz y enlaces de eventos a métodos. |
| [app.py](../base/app.py) | Clases de pantalla, lógica y clase `KivyGeneratedApp`; carga `design.kv`. |
| [main.py](../base/main.py) | Entrada para Android: importa `KivyGeneratedApp` desde `app.py` y la ejecuta. |
| `assets/` | Imágenes y otros recursos que usa la interfaz. |
| [buildozer.spec](../base/buildozer.spec) | Identidad, dependencias y configuración del empaquetado Android. |

### Resolver el nombre `main.py` del builder

El `main.py` descargado del builder **no es el pequeño `main.py` de la plantilla Android**. Al integrar por primera vez un diseño en esta estructura, usa el Python generado como contenido de `app.py` (renombra la descarga antes de incorporarla) y conserva el `main.py` de entrada de la plantilla. Esto solo es seguro cuando todavía no hay lógica propia que conservar; en `base/` ya hay código añadido, así que compara e integra los cambios manualmente.

El wrapper actual contiene:

```python
from app import KivyGeneratedApp

if __name__ == '__main__':
    KivyGeneratedApp().run()
```

Si cambias el nombre de la clase de aplicación, actualiza también ese import y su llamada. Mantén sincronizadas las clases Python y las reglas KV; el generador puede transformar el nombre de pantalla para producir un nombre de clase válido, mientras que la navegación usa el valor de `name`.

### Añadir comportamiento sin perderlo al regenerar

1. Implementa los métodos dentro de las clases correspondientes de `app.py`.
2. Conecta eventos en `design.kv`, por ejemplo `on_release: root.saludar()`, o usa `bind` desde Python.
3. Sigue la [guía de eventos](eventos-kv-python.md) para un ejemplo completo y las reglas de `root`, `self` e `ids`.
4. Antes de volver al builder, guarda una copia o un commit de tus archivos finales.
5. Descarga las nuevas exportaciones por separado y compara sus cambios. Integra la interfaz conservando métodos, imports, eventos, navegación y el wrapper Android.

El navegador no edita directamente los archivos locales de la aplicación. El riesgo de perder código aparece cuando **tú sustituyes manualmente** `app.py`, `design.kv` o el `main.py` de entrada por una exportación nueva. El builder no hace una fusión con tu lógica.

## 4. Probar primero en escritorio

Con Python y Kivy disponibles en tu entorno, ejecuta desde la raíz de la aplicación de referencia (rutas relativas al repositorio):

```bash
cd python/kivy/base
python app.py
```

Desde esa misma carpeta puedes comprobar también la entrada usada para Android:

```bash
python main.py
```

Ejecutar desde la carpeta correcta importa porque el código actual carga `design.kv` mediante una ruta relativa. Comprueba navegación de ida y vuelta, eventos, validaciones, imágenes y tamaños. Las imágenes declaradas en KV deben existir en `assets/`; el builder no las incluye en la descarga del código.

**Corrección manual pendiente en el ejemplo actual de `base/design.kv`:** sustituye `root.manager.transition.speed = '5s'` por `root.manager.transition.duration = 0.5` antes de probar esa navegación. La duración se expresa en segundos con `duration`, no con `speed`. Esta guía no modifica el código fuente.

Una prueba de escritorio no garantiza el comportamiento en Android: después también hay que instalar y probar el APK en un dispositivo compatible.

## 5. Revisar la configuración Android

[buildozer.spec](../base/buildozer.spec) indica qué se empaqueta y para qué plataforma. Antes de construir otra aplicación, revisa al menos:

- `title`, `package.name` y `package.domain`: nombre visible e identidad. La referencia usa `Base` y `org.mauro.kivybase`; no reutilices esa identidad para una aplicación distinta.
- `version`: versión de la aplicación.
- `requirements`: actualmente `python3,kivy==2.3.0`. Añade las dependencias reales y comprueba su compatibilidad con Android; que una biblioteca funcione en escritorio no garantiza que se pueda empaquetar.
- `source.include_exts` y `source.exclude_dirs`: asegúrate de incluir las extensiones de tus recursos y no excluir archivos necesarios.
- `orientation`, `fullscreen` y las opciones `android.*`: la referencia genera un APK debug para ARM64 (`arm64-v8a`), con API mínima 21 y objetivo 33.

La configuración fija una cadena de herramientas para pruebas, no una publicación actualizada para Play Store. Revisa el [README de compilación](../base/README.md) antes de cambiar versiones de Buildozer, python-for-android, SDK o NDK.

## 6. Compilar en GitHub Actions

En este monorepositorio hay dos workflows con funciones diferentes:

| Ubicación | Uso |
| --- | --- |
| [`.github/workflows/base-android-apk.yml`](../../../.github/workflows/base-android-apk.yml), en la raíz del repositorio | Workflow activo: compila desde `python/kivy/base`. |
| [`base/.github/workflows/android-apk.yml`](../base/.github/workflows/android-apk.yml) | Copia para cuando `base/` sea la raíz de un repositorio independiente; compila desde `.`. GitHub no la ejecuta desde esa ubicación anidada en el monorepo. |

Para construir la referencia:

1. Sube a GitHub la aplicación, su configuración y el workflow de la raíz.
2. Abre **Actions → Build Base Android APK**.
3. Para iniciar manualmente, pulsa **Run workflow**. El workflow debe estar en la rama predeterminada para que aparezca ese botón. También se activa con pushes que cambien `python/kivy/base/**` o el propio workflow de la raíz.
4. Espera al resultado y revisa los logs del paso **Build debug APK** si falla. La primera compilación descarga herramientas y dependencias y puede tardar bastante. El workflow acepta automáticamente las licencias del SDK Android; revísalas antes de usarlo.
5. **Solo si la ejecución termina correctamente**, descarga **base-debug-arm64** desde **Artifacts** y descomprime el archivo para obtener el APK. El workflow busca APKs en `python/kivy/base/bin/` y conserva el artefacto durante 14 días.
6. Instala y prueba el APK en un Android ARM64 compatible. Es una compilación debug instalable para pruebas, no una entrega firmada para producción ni una publicación en Play Store; no requiere secretos de firma de release.

### Si creas otra aplicación

Copiar `base/` a otra carpeta **no cambia automáticamente el destino del workflow de la raíz**. Por ejemplo, trabajar en `mi-app/` no hace que el workflow actual la compile.

Además de ajustar nombres, clase de aplicación, recursos y `buildozer.spec`, adapta el workflow que vaya a compilarla: filtros de `push.paths`, `defaults.run.working-directory`, ruta del APK en `upload-artifact`, nombre del workflow y del artefacto para identificar la nueva aplicación. Si quieres conservar la compilación de `base/`, crea un workflow de raíz separado para la nueva app en vez de redirigir el existente sin querer.

Si conviertes la carpeta de la app en un repositorio independiente, la copia standalone debe quedar en `.github/workflows/` de **esa nueva raíz**. Revisa sus filtros si cambias los nombres de archivos; no basta con mantenerla anidada dentro de este monorepositorio.

## Resumen

**Builder HTML para diseñar → JSON para conservar el diseño → KV y Python para integrar → lógica y eventos manuales → prueba de escritorio → configuración Android → GitHub Actions → descarga y prueba del APK.**

Esta documentación describe el proceso y los archivos existentes; no acredita una compilación Android exitosa. La validación final requiere una ejecución correcta en GitHub Actions y una prueba real del APK.
