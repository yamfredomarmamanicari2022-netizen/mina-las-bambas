# proyecto.py - Estimador simple de ley media y cobre fino (datos simulados)

frentes = [
    {"nombre": "Banco 4020", "toneladas": 12000, "ley_cu_pct": 0.72},
    {"nombre": "Banco 4005", "toneladas": 18500, "ley_cu_pct": 0.58},
    {"nombre": "Banco 3990", "toneladas": 9500,  "ley_cu_pct": 0.45},
]

recuperacion_pct = 86.0   # recuperación metalúrgica de ejemplo (%)
precio_cu_usd_lb = 4.20   # precio ficticio de ejemplo (USD/lb)
lb_por_tonelada = 2204.62

total_toneladas = sum(f["toneladas"] for f in frentes)
cobre_contenido_t = sum(f["toneladas"] * (f["ley_cu_pct"] / 100) for f in frentes)
ley_media_pct = (cobre_contenido_t / total_toneladas) * 100
cobre_recuperado_t = cobre_contenido_t * (recuperacion_pct / 100)
valor_estimado_usd = cobre_recuperado_t * lb_por_tonelada * precio_cu_usd_lb

print("=== RESUMEN DIARIO DE PRODUCCIÓN (SIMULACIÓN) ===")
for f in frentes:
    cu_frente = f["toneladas"] * (f["ley_cu_pct"] / 100)
    print(f"- {f['nombre']}: {f['toneladas']:,} t | Ley {f['ley_cu_pct']:.2f}% Cu | Cu contenido: {cu_frente:.2f} t")

print("-" * 50)
print(f"Tonelaje total      : {total_toneladas:,} t")
print(f"Ley media ponderada : {ley_media_pct:.3f} % Cu")
print(f"Cobre contenido     : {cobre_contenido_t:.2f} t")
print(f"Cobre recuperado    : {cobre_recuperado_t:.2f} t (rec. {recuperacion_pct:.1f}%)")
print(f"Valor bruto est.    : USD {valor_estimado_usd:,.2f}")