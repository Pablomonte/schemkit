# schemkit

Utilidades para dibujar **esquemáticos electrónicos profesionales** de forma
reproducible con [schemdraw](https://schemdraw.readthedocs.io/) (Python → SVG).

Pensado para documentación de hardware versionable: los esquemas son **código**,
se regeneran con un comando y rinden SVG vectorial que GitHub muestra inline.

## Qué aporta

- **Paleta semántica de color** — un color por señal lógica (I2C, 1-Wire, ADC,
  RS485, alimentación, masa, advertencias…), consistente entre todos tus esquemas.
- **Configuración de dibujo unificada** (`CONFIG`) para un estilo homogéneo.
- **Títulos y notas que nunca se solapan** — `add_title()` y `add_footer()` se
  posicionan según el *bounding box real* del dibujo, no en coordenadas adivinadas.
  El título incluye una línea separadora tenue al estilo de hoja de datos.
- **`labeled_box()`** para cajas de módulos/dispositivos discretos.

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .            # instala schemkit + schemdraw
```

O simplemente:

```bash
make setup
```

## Uso

```python
import schemdraw
import schemdraw.elements as elm
from schemkit import CONFIG, add_title, add_footer, C_I2C_SDA, C_I2C_SCL

with schemdraw.Drawing(file='bus_i2c.svg', show=False) as d:
    d.config(**CONFIG)

    esp = d.add(elm.Ic(pins=[
        elm.IcPin(name='SDA21', side='right', slot='1/2'),
        elm.IcPin(name='SCL22', side='right', slot='2/2'),
    ]).label('ESP32', loc='center'))

    # ... resto del esquema, usando los colores de la paleta ...
    d.add(elm.Line().at(esp.SDA21).right(6).color(C_I2C_SDA).label('SDA', loc='top'))
    d.add(elm.Line().at(esp.SCL22).right(6).color(C_I2C_SCL).label('SCL', loc='top'))

    add_footer(d, 'Bus I2C compartido — pull-ups internos en los módulos')
    add_title(d, 'Bus I2C')          # SIEMPRE al final
```

> **Regla de oro:** llamá a `add_title()` / `add_footer()` al **final**, con
> todos los elementos ya añadidos, para que el cálculo del bounding box sea exacto.

## Ejemplo completo

[`examples/plantinera_monitor.py`](examples/plantinera_monitor.py) genera 6
esquemáticos reales de un sistema de monitoreo agrícola con ESP32:

```bash
make example          # genera examples/schematics/*.svg
# o:  python examples/plantinera_monitor.py
```

| Esquema | Archivo |
|---|---|
| Pinout ESP32 DevKit V1 | `examples/schematics/sch_esp32_pinout.svg` |
| Bus I2C (SCD30 + BME280) | `examples/schematics/sch_i2c_sensors.svg` |
| Bus 1-Wire (DS18B20 ×N) | `examples/schematics/sch_onewire.svg` |
| Sensores de suelo (ADC) | `examples/schematics/sch_adc_soil.svg` |
| Bus RS485 Modbus | `examples/schematics/sch_rs485_modbus.svg` |
| Diagrama en bloques | `examples/schematics/sch_full_system.svg` |

## Paleta

| Constante | Rol | Color |
|---|---|---|
| `C_I2C_SDA` / `C_I2C_SCL` | I2C SDA / SCL | azul / verde |
| `C_ONEWIRE` | 1-Wire | violeta |
| `C_ADC` | señales ADC | teal |
| `C_RS485_TX/RX/DE` | RS485 TX / RX / DE-RE | naranja / celeste / violeta |
| `C_BUS_A` / `C_BUS_B` | diferencial A+ / B− | verde / azul |
| `C_GPIO` | salidas GPIO | marrón |
| `C_VCC` / `C_GND` | alimentación / masa | rojo / azul oscuro |
| `C_WARN` | advertencias | rojo oscuro |

También disponible como diccionario `COLORS['i2c_sda']`, etc.

## Previsualizar en PNG (opcional)

Los SVG se ven en cualquier navegador y en GitHub. Para exportar PNG:

```bash
pip install cairosvg
python -c "import cairosvg; cairosvg.svg2png(url='examples/schematics/sch_full_system.svg', write_to='/tmp/preview.png', scale=1.2)"
```

## Requisitos

- Python ≥ 3.9
- schemdraw ≥ 0.19 (probado en 0.22)

## Licencia

MIT — ver [LICENSE](LICENSE).
