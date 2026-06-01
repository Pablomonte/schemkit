"""schemkit — utilidades para dibujar esquemáticos electrónicos profesionales con schemdraw.

Provee:
  - Una configuración de dibujo consistente (`CONFIG`).
  - Una paleta de color semántica por señal (`COLORS` + constantes `C_*`).
  - Helpers `add_title()` / `add_footer()` que se posicionan según el bounding
    box real del dibujo, por lo que nunca se solapan con el esquema.
  - `labeled_box()` para cajas de módulos/dispositivos genéricos.

Uso típico:

    import schemdraw
    import schemdraw.elements as elm
    from schemkit import CONFIG, add_title, add_footer, C_I2C_SDA

    with schemdraw.Drawing(file='bus.svg', show=False) as d:
        d.config(**CONFIG)
        # ... agregar elementos ...
        add_footer(d, 'Notas al pie')
        add_title(d, 'Mi esquema')   # se llama al final
"""

import schemdraw
import schemdraw.elements as elm

__version__ = '0.1.0'

# --- Tema y configuración global de dibujo ---
schemdraw.theme('default')

#: Configuración para `Drawing.config(**CONFIG)`.
CONFIG = {'fontsize': 11, 'unit': 3.2, 'lw': 1.6, 'font': 'sans-serif'}

# --- Paleta semántica (un color por rol lógico) ---
TITLE_COLOR = '#111827'  # gris casi negro — títulos
NOTE_COLOR  = '#6b7280'  # gris medio — notas al pie / pines sin uso
RULE_COLOR  = '#d1d5db'  # gris claro — línea separadora del encabezado

C_I2C_SDA   = '#2563eb'  # azul     — I2C SDA
C_I2C_SCL   = '#16a34a'  # verde    — I2C SCL
C_ONEWIRE   = '#9333ea'  # violeta  — 1-Wire
C_ADC       = '#0d9488'  # teal     — señales ADC
C_RS485_TX  = '#ea580c'  # naranja  — RS485 TX / DI
C_RS485_RX  = '#0284c7'  # celeste  — RS485 RX / RO
C_RS485_DE  = '#7c3aed'  # violeta  — RS485 DE/RE
C_BUS_A     = '#15803d'  # verde    — diferencial A+ (D+)
C_BUS_B     = '#1e40af'  # azul     — diferencial B- (D-)
C_GPIO      = '#92400e'  # marrón   — salidas GPIO genéricas
C_VCC       = '#dc2626'  # rojo     — alimentación
C_GND       = '#172554'  # azul osc — masa
C_WARN      = '#b91c1c'  # rojo osc — advertencias

#: Paleta como diccionario, por si se prefiere acceso por clave.
COLORS = {
    'title': TITLE_COLOR, 'note': NOTE_COLOR, 'rule': RULE_COLOR,
    'i2c_sda': C_I2C_SDA, 'i2c_scl': C_I2C_SCL, 'onewire': C_ONEWIRE,
    'adc': C_ADC, 'rs485_tx': C_RS485_TX, 'rs485_rx': C_RS485_RX,
    'rs485_de': C_RS485_DE, 'bus_a': C_BUS_A, 'bus_b': C_BUS_B,
    'gpio': C_GPIO, 'vcc': C_VCC, 'gnd': C_GND, 'warn': C_WARN,
}


def add_title(d, text, pad=1.4):
    """Agrega un título centrado por encima del bounding box real del dibujo,
    con una línea separadora tenue al estilo de hoja de datos.

    Debe llamarse al FINAL (con todos los elementos ya añadidos) para que la
    posición sea exacta y nunca se solape con el esquema.
    """
    bb = d.get_bbox()
    cx = (bb.xmin + bb.xmax) / 2
    rule_y = bb.ymax + pad * 0.55
    d.add(elm.Line().at((bb.xmin, rule_y)).to((bb.xmax, rule_y))
          .color(RULE_COLOR).linewidth(1.0))
    d.add(elm.Label().at((cx, rule_y + 0.3)).label(
        text, fontsize=15, color=TITLE_COLOR, halign='center', valign='bottom'))


def add_footer(d, text, pad=1.2):
    """Agrega una nota al pie centrada por debajo del bounding box del dibujo."""
    bb = d.get_bbox()
    cx = (bb.xmin + bb.xmax) / 2
    y = bb.ymin - pad
    d.add(elm.Label().at((cx, y)).label(
        text, fontsize=9, color=NOTE_COLOR, halign='center', valign='top'))


def labeled_box(d, center, w, h, label, fontsize=8, color='black'):
    """Dibuja una caja rectangular con etiqueta centrada (para módulos o
    dispositivos discretos que no son ICs con pines schemdraw).

    Devuelve un dict con las coordenadas útiles de los bordes.
    """
    cx, cy = center
    left, right = cx - w / 2, cx + w / 2
    top, bot = cy + h / 2, cy - h / 2
    d.add(elm.Line().at((left, top)).to((right, top)).color(color))
    d.add(elm.Line().at((right, top)).to((right, bot)).color(color))
    d.add(elm.Line().at((right, bot)).to((left, bot)).color(color))
    d.add(elm.Line().at((left, bot)).to((left, top)).color(color))
    d.add(elm.Label().at((cx, cy)).label(label, fontsize=fontsize))
    return {'left': left, 'right': right, 'top': top, 'bot': bot,
            'cx': cx, 'cy': cy}


__all__ = [
    '__version__', 'CONFIG', 'COLORS',
    'TITLE_COLOR', 'NOTE_COLOR', 'RULE_COLOR',
    'C_I2C_SDA', 'C_I2C_SCL', 'C_ONEWIRE', 'C_ADC',
    'C_RS485_TX', 'C_RS485_RX', 'C_RS485_DE', 'C_BUS_A', 'C_BUS_B',
    'C_GPIO', 'C_VCC', 'C_GND', 'C_WARN',
    'add_title', 'add_footer', 'labeled_box',
]
