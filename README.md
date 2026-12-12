# Tarificación de Seguros de Auto por Frecuencia y Severidad

**Autora:** Gisela Yamilet Cruz Herrera — Actuaría y Ciencia de Datos, Universidad Michoacana de San Nicolás de Hidalgo (UMSNH)

## Resumen ejecutivo

Estimación actuarial de la prima pura y la prima comercial de un seguro de auto descomponiendo el riesgo en frecuencia de siniestros y severidad media, con relatividades por zona, grupo de edad y uso del vehículo.

## Resultados clave

| Indicador | Valor |
|---|---|
| Pólizas analizadas | 2,500 |
| Siniestros totales | 396 |
| Frecuencia global | 0.1584 siniestros por póliza |
| Severidad media | $42,857.05 |
| Prima pura global | $6,788.56 |
| Prima comercial global | $10,667.73 |
| Prima pura zona: rural | $3,591.01 (relatividad 0.53, comercial $5,643.01) |
| Prima pura zona: suburbana | $5,737.67 (relatividad 0.85, comercial $9,016.34) |
| Prima pura zona: urbana | $8,722.19 (relatividad 1.28, comercial $13,706.30) |
| Prima pura grupo_edad: 18-24 | $10,386.61 (relatividad 1.53, comercial $16,321.82) |
| Prima pura grupo_edad: 25-34 | $6,169.94 (relatividad 0.91, comercial $9,695.61) |
| Prima pura grupo_edad: 35-49 | $6,558.89 (relatividad 0.97, comercial $10,306.82) |
| Prima pura grupo_edad: 50-64 | $5,633.62 (relatividad 0.83, comercial $8,852.83) |
| Prima pura grupo_edad: 65+ | $9,804.55 (relatividad 1.44, comercial $15,407.16) |
| Prima pura uso: comercial | $9,295.99 (relatividad 1.37, comercial $14,607.98) |
| Prima pura uso: particular | $6,332.12 (relatividad 0.93, comercial $9,950.48) |

## Estructura del repositorio

```
.
├── README.md                  <- este archivo
├── requirements.txt           <- dependencias (solo matplotlib opcional)
├── data/
│   └── polizas_auto.csv            <- datos de entrada
├── docs/
│   ├── documento_teorico.pdf  <- justificación, marco teórico y metodología
│   └── documento_teorico.md   <- misma versión en Markdown
├── src/
│   └── tarificacion_seguros_auto.py          <- código principal
└── outputs/                   <- resultados generados al ejecutar
```

## Requisitos

- Python 3.10 o superior. El código usa únicamente la biblioteca estándar.
- Opcional: `matplotlib` para generar la gráfica en `outputs/` (`pip install -r requirements.txt`).

## Cómo ejecutarlo

Desde la raíz del repositorio:

```bash
python src/tarificacion_seguros_auto.py
```

El programa lee `data/polizas_auto.csv` con rutas relativas, imprime los resultados en pantalla y guarda en `outputs/` los archivos `resultados.txt`, `resultados.json` y las tablas/gráficas del proyecto. No requiere rutas locales ni configuración adicional.

## Datos

Archivo `data/polizas_auto.csv`. Datos sintéticos reproducibles con semilla fija, generados para este portafolio con estructura realista; no contienen información personal.

| Variable | Descripción |
|---|---|
| `edad_conductor` | Edad del conductor (años) |
| `antiguedad_vehiculo_anios` | Antigüedad del vehículo (años) |
| `zona` | Zona de circulación: urbana, suburbana o rural |
| `uso` | Uso del vehículo: particular o comercial |
| `suma_asegurada` | Suma asegurada (MXN) |
| `num_siniestros` | Número de siniestros en el periodo |
| `monto_siniestros` | Monto total de siniestros (MXN) |

## Metodología (resumen)

1. Generación de una cartera sintética reproducible de 2,500 pólizas con semilla fija: frecuencia Poisson dependiente del perfil y severidad lognormal por siniestro; sin datos personales.
2. Cálculo de frecuencia, severidad y prima pura globales de la cartera.
3. Segmentación por zona (urbana, suburbana, rural), grupo de edad del conductor y uso del vehículo.
4. Cálculo de relatividades de cada segmento frente a la prima pura global.
5. Aplicación de recargos: 10% de seguridad sobre la prima pura, 25% de gastos y 5% de utilidad sobre la prima comercial.
6. Exportación de la tabla tarifaria completa a outputs/tarifas_por_segmento.csv.

El detalle completo (porqué, para qué y cómo), el marco teórico con fórmulas, la interpretación de resultados y las limitaciones están en [`docs/documento_teorico.pdf`](docs/documento_teorico.pdf).

## Limitaciones

- Los datos son sintéticos y reproducibles (semilla fija documentada en el código de generación del portafolio): reproducen estructura y relaciones realistas para demostrar la metodología, pero ningún resultado debe usarse para decisiones reales sin recalibrar con datos de la institución.
- El análisis es univariado por segmento o con un solo modelo base; con datos reales convendría contrastar modelos alternativos (por ejemplo, modelos lineales generalizados en tarificación o métodos de machine learning en scoring) y validar estabilidad temporal.
- No se incorporan variables externas (macroeconomía, precios de la competencia, cambios regulatorios) que en la práctica pueden mover los resultados.
