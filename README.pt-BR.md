# ara1942 · Home Garden Harvest Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Saiba quando as fileiras estão prontas — e o que a cozinha faz com elas.**

## O que faz

Estima a maturidade a partir dos dias desde o plantio ajustados pelo sol, o rendimento esperado por cultura, dias até a colheita, janela de colheita, balanço semanal de água e um uso de cozinha para a colheita.

## Demo (determinística, offline)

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

![Captura de tela](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1942 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1942 serve        # http://127.0.0.1:19420
./bin/ara1942 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês por padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1942","porta":19420}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/harvest` | cálculo principal, corpo JSON como `exemplo/harvest.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos centrais, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Tempos e rendimentos são estimativas fixas de horta temperada; variedade, solo, pragas e clima mudam muito. Consulte orientação local e lave a colheita antes de comer.

## Licença

MIT — veja [LICENSE](LICENSE). Parte da família ARA (allyxzs).
