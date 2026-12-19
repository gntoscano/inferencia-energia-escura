# Inferência estatística clássica, do zero até a energia escura

Diário de estudo da minha iniciação científica em **inferência estatística**. Estou aprendendo a teoria clássica (frequentista) passo a passo, implementando tudo em Python, com um objetivo final: **reproduzir a evidência da energia escura** a partir de 1590 supernovas do catálogo [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease), usando só as ferramentas aprendidas aqui.

Em 1998, medições do brilho de supernovas distantes mostraram que a expansão do universo está acelerando, o que rendeu o Nobel de Física de 2011. A pergunta deste projeto é: **com que confiança estatística dá para afirmar isso?**

## Trilha de estudo

| Aula | Tema | Status |
|---|---|---|
| 1 | Modelo estatístico e verossimilhança | 🟡 em andamento |
| 2 | Estimador de máxima verossimilhança (EMV) e Newton-Raphson | ⬜ |
| 3 | Normal multivariada, covariância e parâmetros de incômodo | ⬜ |
| 4 | Informação de Fisher e cota de Cramér-Rao | ⬜ |
| 5 | Intervalos de confiança e método delta | ⬜ |
| 6 | Simulação de Monte Carlo: testando a teoria | ⬜ |
| 7 | Testes de hipótese, Neyman-Pearson e razão de verossimilhanças | ⬜ |
| 8 | Teorema de Wilks, p-valor, poder e a energia escura | ⬜ |

Cada aula tem um notebook de exercícios em [`estudos/`](estudos/): primeiro um exemplo pequeno (medir o brilho de uma estrela), depois a aplicação às supernovas.

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
python baixar_dados.py          # baixa o catálogo Pantheon+ para data/raw/
jupyter notebook estudos/
```

## Referências

* Casella & Berger, *Statistical Inference* (2ª ed.).
* Riess et al. (1998), AJ 116, 1009; Perlmutter et al. (1999), ApJ 517, 565.
* Scolnic et al. (2022), ApJ 938, 113; Brout et al. (2022), ApJ 938, 110 (Pantheon+).
