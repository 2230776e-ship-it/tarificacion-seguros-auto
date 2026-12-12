# Tarificación de Seguros de Auto por Frecuencia y Severidad

**Gisela Yamilet Cruz Herrera**
Actuaría y Ciencia de Datos — Universidad Michoacana de San Nicolás de Hidalgo (UMSNH)
Documento teórico y metodológico — Portafolio Profesional en GitHub

## Resumen

Estimación actuarial de la prima pura y la prima comercial de un seguro de auto descomponiendo el riesgo en frecuencia de siniestros y severidad media, con relatividades por zona, grupo de edad y uso del vehículo.

## 1. Porqué: problemática y contexto

Una aseguradora cobra hoy una prima por un riesgo futuro incierto. Si la prima es demasiado baja, la siniestralidad supera el ingreso y la cartera pierde dinero; si es demasiado alta, los clientes de bajo riesgo se van con la competencia y solo quedan los de alto riesgo (selección adversa).

Además, cobrar lo mismo a todos los conductores es inequitativo e ineficiente: un conductor joven en zona urbana con uso comercial no representa el mismo riesgo que un conductor experimentado en zona rural con uso particular.

## 2. Para qué: objetivo e impacto

Calcular la prima pura (costo esperado de los siniestros por póliza) y la prima comercial (con recargos de seguridad, gastos y utilidad), diferenciando el precio por segmentos de riesgo medibles.

El resultado es una tarifa técnica defendible: cada segmento paga en proporción a su riesgo esperado, que es el principio central de la tarificación actuarial.

## 3. Cómo: marco teórico

### Modelo frecuencia-severidad

El costo total de siniestros de una póliza se descompone en dos componentes: el número de siniestros (frecuencia) y el costo medio por siniestro (severidad). La prima pura es el producto de ambos: Prima pura = Frecuencia esperada × Severidad esperada. Esta descomposición permite identificar si un segmento es caro porque choca seguido o porque sus choques cuestan más.

La frecuencia suele modelarse con distribuciones de conteo como Poisson y la severidad con distribuciones de cola pesada como la lognormal o gamma, porque unos pocos siniestros concentran gran parte del costo.

### Relatividades y prima comercial

La relatividad de un segmento es el cociente entre su prima pura y la prima pura global: una relatividad de 1.40 significa que ese segmento cuesta 40% más que el promedio y su tarifa debe reflejarlo. La prima comercial se obtiene cargando la prima pura: Prima comercial = Prima pura × (1 + recargo de seguridad) / (1 - gastos - utilidad), de modo que la prima cobrada cubra siniestros, operación y un margen.

## 4. Metodología paso a paso

1. Generación de una cartera sintética reproducible de 2,500 pólizas con semilla fija: frecuencia Poisson dependiente del perfil y severidad lognormal por siniestro; sin datos personales.
2. Cálculo de frecuencia, severidad y prima pura globales de la cartera.
3. Segmentación por zona (urbana, suburbana, rural), grupo de edad del conductor y uso del vehículo.
4. Cálculo de relatividades de cada segmento frente a la prima pura global.
5. Aplicación de recargos: 10% de seguridad sobre la prima pura, 25% de gastos y 5% de utilidad sobre la prima comercial.
6. Exportación de la tabla tarifaria completa a outputs/tarifas_por_segmento.csv.

## 5. Datos y variables

Archivo `data/polizas_auto.csv`. Datos sintéticos reproducibles con semilla fija, generados para este portafolio con estructura y relaciones realistas; no contienen información personal.

| Variable | Descripción |
|---|---|
| `edad_conductor` | Edad del conductor (años) |
| `antiguedad_vehiculo_anios` | Antigüedad del vehículo (años) |
| `zona` | Zona de circulación: urbana, suburbana o rural |
| `uso` | Uso del vehículo: particular o comercial |
| `suma_asegurada` | Suma asegurada (MXN) |
| `num_siniestros` | Número de siniestros en el periodo |
| `monto_siniestros` | Monto total de siniestros (MXN) |

## 6. Resultados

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

## 7. Interpretación

La cartera presenta una frecuencia de 0.1584 siniestros por póliza y una severidad media de $42,857.05, lo que da una prima pura de $6,788.56 y una prima comercial de $10,667.73 tras los recargos.

Por zona, la prima pura urbana ($8,722.19, relatividad 1.28) supera ampliamente a la rural ($3,591.01, relatividad 0.53), reflejando mayor exposición al tránsito. Por edad, el grupo 18-24 es el más costoso ($10,386.61, relatividad 1.53) y por uso, el comercial ($9,295.99, relatividad 1.37) cuesta más que el particular ($6,332.12).

Cobrar una prima única promedio sobrecargaría a los segmentos de bajo riesgo y subsidiaría a los de alto riesgo, incentivando que los buenos conductores abandonen la cartera. La tabla de relatividades permite construir una tarifa diferenciada y técnicamente justificada.

## 8. Limitaciones

- Los datos son sintéticos y reproducibles (semilla fija documentada en el código de generación del portafolio): reproducen estructura y relaciones realistas para demostrar la metodología, pero ningún resultado debe usarse para decisiones reales sin recalibrar con datos de la institución.
- El análisis es univariado por segmento o con un solo modelo base; con datos reales convendría contrastar modelos alternativos (por ejemplo, modelos lineales generalizados en tarificación o métodos de machine learning en scoring) y validar estabilidad temporal.
- No se incorporan variables externas (macroeconomía, precios de la competencia, cambios regulatorios) que en la práctica pueden mover los resultados.

## 9. Conclusiones

El proyecto cumple su objetivo con un procedimiento reproducible de principio a fin: cualquier persona puede clonar el repositorio, ejecutar un solo comando y obtener exactamente los resultados reportados en este documento. La metodología es la misma que se aplica en la práctica profesional del área, y el paso siguiente natural sería recalibrarla con datos reales de una institución.

## Referencias

- Klugman, S. A., Panjer, H. H. y Willmot, G. E. (2019). Loss Models: From Data to Decisions (5.ª ed.). Wiley.
- Werner, G. y Modlin, C. (2016). Basic Ratemaking (5.ª ed.). Casualty Actuarial Society.
- De Jong, P. y Heller, G. Z. (2008). Generalized Linear Models for Insurance Data. Cambridge University Press.
