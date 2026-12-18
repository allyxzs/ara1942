# ara1942 · Home Garden Harvest Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Sabe cuándo las hileras están listas y qué hace la cocina con ellas.**

## Qué hace

Estima la madurez desde los días de plantación ajustados por el sol, el rendimiento esperado por cultivo, días hasta la cosecha, ventana de cosecha, balance semanal de agua y un uso de cocina.

## Demo (determinista, sin conexión)

```bash
./bin/ara1942 demo
./bin/ara1942 harvest exemplo/harvest.json
```

```json
{
  "crop": "tomato",
  "maturity_pct": 82.9,
  "days_to_harvest": 12,
  "harvest_window_days": 21,
  "expected_yield_kg": 24.0,
  "water_needed_l": 30.0,
  "water_balance_l": 0.0,
  "pick_every_days": 3,
  "kitchen_use": "sauce, salads and salsa; freeze surplus as passata",
  "warnings": []
}
```

![Captura de pantalla](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1942 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1942 serve        # http://127.0.0.1:19420
./bin/ara1942 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1942","porta":19420}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/harvest` | cálculo principal, cuerpo JSON como `exemplo/harvest.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, validación, determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Tiempos y rendimientos son estimaciones fijas de huerta templada; variedad, suelo, plagas y clima los mueven mucho. Consulta consejo local y lava la cosecha antes de comer.

## Licencia

MIT — ver [LICENSE](LICENSE). Parte de la familia ARA (allyxzs).
