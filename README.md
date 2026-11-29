# SEPA Guía

Guía de consulta rápida de Bomberos de Asturias (SEPA) para las tablets y móviles de los parques. Funciona sin conexión una vez abierta con red (se puede instalar como app desde el navegador).

## Estructura

```
index.html, css/, js/, sw.js      → la app (no hace falta tocarla para añadir contenido)
data/indice.json                  → categorías y fichas que aparecen en la guía
data/indicativos/*.json           → fichas de indicativos
data/procedimientos/*.json        → fichas de procedimientos
esquemas/                         → imágenes de los esquemas (PNG/SVG/JPG)
```

## Añadir o cambiar una ficha

1. Si es nueva, se da de alta en `data/indice.json` dentro de su categoría (`id`, `titulo`, `icono`, `estado`, `archivo`).
2. La ficha es un JSON con `titulo`, `estado` (`pendiente` · `borrador` · `vigente`), `fuente`, `actualizado` y una lista de `bloques`:

| tipo        | campos                                   |
|-------------|------------------------------------------|
| `texto`     | `titulo`, `texto` (texto o lista)        |
| `pasos`     | `titulo`, `pasos` (lista numerada)       |
| `lista`     | `titulo`, `elementos`                    |
| `tabla`     | `titulo`, `columnas`, `filas`            |
| `imagen`    | `titulo`, `src` (en `esquemas/`), `pie`  |
| `aviso`     | `titulo`, `texto`, `nivel` (`critico`)   |
| `pendiente` | `texto`                                  |

`**texto**` se muestra en negrita. Todo el texto de las fichas entra en el buscador.

Las imágenes de esquemas se amplían a pantalla completa al tocarlas.
