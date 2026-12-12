#!/usr/bin/env python3
"""
Tarificacion de seguros de auto por frecuencia y severidad.
Autor: Gisela Yamilet Cruz Herrera
Lee data/polizas_auto.csv, estima frecuencia, severidad y prima pura por
segmento, y calcula la prima comercial con recargos. Solo biblioteca estandar;
matplotlib es opcional y solo se usa para la grafica.
"""
import csv, json
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "polizas_auto.csv"
OUT = BASE / "outputs"
RECARGO_GASTOS = 0.25      # gastos de administracion y adquisicion
RECARGO_UTILIDAD = 0.05    # margen de utilidad
RECARGO_SEGURIDAD = 0.10   # recargo de seguridad sobre la prima pura

def grupo_edad(edad):
    if edad < 25: return "18-24"
    if edad < 35: return "25-34"
    if edad < 50: return "35-49"
    if edad < 65: return "50-64"
    return "65+"

def cargar():
    with open(DATA, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for f in filas:
        f["edad_conductor"] = int(f["edad_conductor"])
        f["num_siniestros"] = int(f["num_siniestros"])
        f["monto_siniestros"] = float(f["monto_siniestros"])
        f["grupo_edad"] = grupo_edad(f["edad_conductor"])
    return filas

def resumen(filas):
    """Frecuencia, severidad, prima pura y prima comercial de un segmento."""
    n = len(filas)
    siniestros = sum(f["num_siniestros"] for f in filas)
    monto = sum(f["monto_siniestros"] for f in filas)
    frecuencia = siniestros/n if n else 0.0
    severidad = monto/siniestros if siniestros else 0.0
    prima_pura = frecuencia*severidad
    prima_comercial = prima_pura*(1+RECARGO_SEGURIDAD)/(1-RECARGO_GASTOS-RECARGO_UTILIDAD)
    return {"polizas": n, "siniestros": siniestros, "monto_total": round(monto, 2),
            "frecuencia": round(frecuencia, 4), "severidad": round(severidad, 2),
            "prima_pura": round(prima_pura, 2), "prima_comercial": round(prima_comercial, 2)}

def por_segmento(filas, campo, prima_pura_global):
    grupos = defaultdict(list)
    for f in filas:
        grupos[f[campo]].append(f)
    salida = {}
    for nombre in sorted(grupos):
        r = resumen(grupos[nombre])
        r["relatividad"] = round(r["prima_pura"]/prima_pura_global, 4) if prima_pura_global else 0
        salida[nombre] = r
    return salida

def grafica(segmentos):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    nombres = list(segmentos); primas = [segmentos[n]["prima_pura"] for n in nombres]
    plt.figure(figsize=(6, 4))
    plt.bar(nombres, primas, color="#2E6DA4")
    plt.ylabel("Prima pura anual (MXN)"); plt.xlabel("Zona")
    plt.title("Prima pura por zona - Seguro de auto"); plt.grid(axis="y", alpha=0.3)
    plt.tight_layout(); plt.savefig(OUT/"prima_pura_por_zona.png", dpi=150); plt.close()

def main():
    OUT.mkdir(exist_ok=True)
    filas = cargar()
    global_ = resumen(filas)
    segmentos = {campo: por_segmento(filas, campo, global_["prima_pura"])
                 for campo in ["zona", "grupo_edad", "uso"]}
    resultados = {"global": global_, "segmentos": segmentos,
                  "recargos": {"gastos": RECARGO_GASTOS, "utilidad": RECARGO_UTILIDAD,
                               "seguridad": RECARGO_SEGURIDAD}}
    (OUT/"resultados.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False),
                                       encoding="utf-8")
    with open(OUT/"tarifas_por_segmento.csv", "w", newline="", encoding="utf-8") as f:
        esc = csv.writer(f)
        esc.writerow(["segmento_tipo","segmento","polizas","siniestros","frecuencia",
                      "severidad","prima_pura","relatividad","prima_comercial"])
        for tipo, segs in segmentos.items():
            for nombre, r in segs.items():
                esc.writerow([tipo, nombre, r["polizas"], r["siniestros"], r["frecuencia"],
                              r["severidad"], r["prima_pura"], r["relatividad"],
                              r["prima_comercial"]])
    grafica(segmentos["zona"])
    lineas = ["TARIFICACION DE SEGUROS DE AUTO - RESULTADOS",
              f"Polizas: {global_['polizas']} | Siniestros: {global_['siniestros']} | "
              f"Monto total: ${global_['monto_total']:,.2f}",
              f"Frecuencia global: {global_['frecuencia']:.4f} | "
              f"Severidad media: ${global_['severidad']:,.2f}",
              f"Prima pura global: ${global_['prima_pura']:,.2f} | "
              f"Prima comercial: ${global_['prima_comercial']:,.2f}", ""]
    for tipo, segs in segmentos.items():
        lineas.append(f"Por {tipo}:")
        for nombre, r in segs.items():
            lineas.append(f"  {nombre}: frecuencia={r['frecuencia']:.4f} "
                          f"severidad=${r['severidad']:,.2f} prima_pura=${r['prima_pura']:,.2f} "
                          f"relatividad={r['relatividad']:.2f} "
                          f"prima_comercial=${r['prima_comercial']:,.2f}")
    (OUT/"resultados.txt").write_text("\n".join(lineas)+"\n", encoding="utf-8")
    print("\n".join(lineas))

if __name__ == "__main__":
    main()
