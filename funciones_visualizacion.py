
import matplotlib.pyplot as plt

# Dashboard logístico
def generar_dashboard(centros, zonas, n_observados):
    fig, ax = plt.subplots(2, 3, figsize=(18, 10))

    fig.suptitle("UrbanFast Logistics - Dashboard operacional",
                 fontsize=20, fontweight="bold")

    # Cumpl. CD
    centros["cumplimiento_pct"].plot(
        kind="bar", ax=ax[0, 0], color="#2878B5"
    )
    ax[0, 0].set_title("Cumplimiento de plazos por CD")
    ax[0, 0].set_ylabel("Porcentaje (%)")
    ax[0, 0].set_ylim(0, 100)

    # Tiempo por zona
    zonas["tiempo_promedio"].plot(
        kind="bar", ax=ax[0, 1], color="#E69F00"
    )
    ax[0, 1].set_title("Tiempo promedio por zona")
    ax[0, 1].set_ylabel("Horas")

    # Vol. envíos
    centros[["programados", "entregados"]].plot(
        kind="bar", ax=ax[0, 2],
        color=["#2878B5", "#2A9D8F"]
    )
    ax[0, 2].set_title("Envíos programados vs entregados")
    ax[0, 2].set_ylabel("Cantidad")

    # Incidencias
    centros["incidencias_prom"].plot(
        kind="bar", ax=ax[1, 0], color="#D9534F"
    )
    ax[1, 0].set_title("Incidencias promedio por CD")
    ax[1, 0].set_ylabel("Incidencias")

    # Costos operativos
    (centros["costo_prom"] / 1000000).plot(
        kind="bar", ax=ax[1, 1], color="#756BB1"
    )
    ax[1, 1].set_title("Costo operativo promedio por CD")
    ax[1, 1].set_ylabel("Millones de unidades monetarias")

    # Cumpl. por zona
    zonas["cumplimiento_pct"].plot(
        kind="bar", ax=ax[1, 2], color="#2A9D8F"
    )
    ax[1, 2].set_title("Cumplimiento de plazos por zona")
    ax[1, 2].set_ylabel("Porcentaje (%)")
    ax[1, 2].set_ylim(0, 100)

    # Formato gráficos
    for grafico in ax.flat:
        grafico.tick_params(axis="x", rotation=0)
        grafico.set_xlabel("")
        grafico.grid(axis="y", alpha=0.2)

    fig.text(
        0.5, 0.02,
        f"Nota: {n_observados} registros presentan más envíos entregados que programados.",
        ha="center", fontsize=10
    )

    plt.tight_layout(rect=[0, 0.05, 1, 0.94])
    plt.savefig("dashboard_logistico.png", dpi=300,
                bbox_inches="tight")
    plt.show()
