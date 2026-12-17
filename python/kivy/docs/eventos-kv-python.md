# Conectar eventos entre KV y Python

En Kivy, el archivo `.kv` describe la interfaz y conecta las acciones del usuario con métodos de las clases de `app.py`. La regla práctica es: **KV declara qué acción dispara el evento; Python implementa lo que debe ocurrir**.

Esta guía usa `base/` como referencia. Los ejemplos son cambios que puedes aplicar manualmente; esta documentación no modifica la aplicación.

## 1. Entender la conexión que ya existe

En `base/design.kv`, dentro de la regla `<Screen2>`, hay un botón con:

```kv
Button:
    text: 'animar label'
    on_release: root.saludar()
```

En `base/app.py`, la clase correspondiente contiene:

```python
class Screen2(Screen):
    def saludar(self):
        anim = Animation(x=100, y=100) + Animation(x=100, y=100)
        anim.start(self.ids.texto_screen)
```

El recorrido es:

1. El usuario suelta el botón.
2. Kivy emite `on_release`.
3. `root.saludar()` llama al método de la instancia de `Screen2`.
4. Python encuentra el widget `texto_screen` mediante `self.ids` y aplica la animación.

El método se llama `saludar`, pero en la aplicación actual anima una etiqueta: el nombre del método no determina su comportamiento.

## 2. Qué significan `root`, `self`, `app` e `id`

| Expresión | Significado |
| --- | --- |
| `root` en `<Screen2>:` | La instancia de `Screen2`, raíz de esa regla KV; no necesariamente la raíz de toda la aplicación. |
| `self` dentro de un `Button` en KV | Ese botón. |
| `app` en KV | La instancia de la clase `App` en ejecución. |
| `self` dentro de un método Python | El objeto cuyo método se está ejecutando; en `Screen2.saludar`, la pantalla. |
| `id: texto_screen` | Nombre local para localizar un widget desde la raíz de su regla. No lleva comillas. |
| `self.ids.texto_screen` en Python | Acceso al widget registrado en los `ids` de esa pantalla. |

Los `ids` no son variables globales. Un widget declarado dentro de `<Screen2>` no se busca automáticamente con `app.root.ids`: en este proyecto, `app.root` es el `RootScreenManager`, no `Screen2`.

## 3. Ejemplo: escribir un nombre y mostrar un saludo

Este ejemplo **reemplaza** la regla `<Screen2>` y su clase Python para enseñar una interacción sencilla. No lo pegues como una segunda definición duplicada. Conserva el resto de las pantallas, el gestor y el arranque de la aplicación.

### Interfaz: `design.kv`

```kv
<Screen2>:
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(10)
        padding: dp(16)

        TextInput:
            id: nombre_input
            hint_text: 'Escribe tu nombre'
            multiline: False
            on_text_validate: root.saludar()

        Label:
            id: texto_screen
            text: 'Aquí aparecerá tu saludo'

        Button:
            id: saludar_button
            text: 'Saludar'
            on_release: root.saludar()

        Button:
            text: 'Volver'
            on_release: root.manager.current = 'MainScreen'
```

### Comportamiento: `app.py`

Sustituye la clase `Screen2` existente por esta; el import de `Screen` ya está en el archivo:

```python
class Screen2(Screen):
    def saludar(self):
        nombre = self.ids.nombre_input.text.strip()
        if not nombre:
            self.ids.texto_screen.text = 'Primero escribe tu nombre'
            return
        self.ids.texto_screen.text = f'Hola, {nombre}'
```

Prueba desde la carpeta de la aplicación:

```bash
python app.py
```

Entra en `Screen2`, escribe un nombre y pulsa **Saludar**. La etiqueta debe mostrar el saludo. También puedes pulsar Enter en el campo, porque `multiline: False` permite emitir `on_text_validate`. Con el campo vacío o con espacios, debe aparecer el mensaje de validación.

Si partes del ejemplo actual de `base/`, antes de probar la navegación sustituye `root.manager.transition.speed = '5s'` por `root.manager.transition.duration = 0.5`: la duración de la transición se configura con `duration`, en segundos, no con `speed`. La guía señala esta corrección; no la aplica a tus archivos.

## 4. Alternativa: conectar el botón desde Python con `bind`

No es obligatorio declarar todos los eventos en KV. Para conectar **el mismo botón** desde Python:

1. Conserva `id: saludar_button` en KV.
2. Elimina **solo** `on_release: root.saludar()` de ese botón.
3. Añade estos métodos dentro de la clase `Screen2` del ejemplo anterior, conservando también `saludar`:

```python
    def on_kv_post(self, base_widget):
        self.ids.saludar_button.bind(on_release=self._on_saludar)

    def _on_saludar(self, button):
        self.saludar()
```

`on_kv_post` se ejecuta después de aplicar las reglas KV, cuando los `ids` de esta interfaz ya están disponibles. El callback `_on_saludar` recibe el botón que emitió el evento; no es el mismo contrato que llamar a `root.saludar()` directamente desde KV.

En `bind`, pasa la referencia al método, **sin paréntesis**:

```python
# Correcto: registra la función para ejecutarla después.
self.ids.saludar_button.bind(on_release=self._on_saludar)

# Incorrecto: ejecutaría el método al registrar la conexión.
# self.ids.saludar_button.bind(on_release=self._on_saludar())
```

No conectes la misma acción desde KV y desde `bind` a la vez: un clic podría ejecutar la lógica dos veces. El evento Enter del `TextInput` puede seguir declarado en KV, porque es una acción distinta.

## 5. Elegir el evento correcto

| Evento o enlace | Cuándo ocurre | Uso habitual |
| --- | --- | --- |
| `on_press` | Al presionar el botón. | Respuesta inmediata al toque. |
| `on_release` | Al soltar el botón. | Confirmar una acción. |
| `on_text_validate` | Al pulsar Enter en un `TextInput` de una línea. | Enviar un formulario. |
| `on_text` en KV / `bind(text=...)` en Python | Cuando cambia la propiedad `text`, incluso desde código. | Reaccionar a cambios del contenido. |

En Python, un callback de `bind(on_release=...)` recibe el widget. Un callback de propiedad como `bind(text=...)` recibe el widget y el nuevo valor, además del `self` de un método de instancia.

## Errores frecuentes

- **Método inexistente:** comprueba que `saludar` está en la clase que corresponde a la regla KV y que está correctamente indentado.
- **`id` inexistente:** comprueba el nombre, la regla que lo contiene y el momento en que intentas acceder a él. No accedas a estos `ids` antes de construir la interfaz.
- **La pantalla no cambia:** `root.manager.current` debe coincidir con `name`, no necesariamente con el nombre de la clase. En `base/`, el destino es `'Screen2'`; en `mi-app/` hay nombres distintos.
- **La acción ocurre dos veces:** busca conexiones duplicadas en KV y Python.
- **La interfaz se bloquea:** un evento no debe ejecutar tareas largas de forma síncrona. Diseña ese trabajo por separado y actualiza la UI de manera segura.
- **Se pierde la lógica al exportar otra vez:** guarda una copia o un commit antes de sustituir archivos generados por el builder.

## Siguiente paso

Consulta el [flujo de trabajo completo](flujo-de-trabajo.md) para pasar del diseño visual a la compilación Android.

Referencias oficiales: [lenguaje KV](https://kivy.org/doc/stable/guide/lang.html) y [eventos y propiedades](https://kivy.org/doc/stable/api-kivy.event.html).
