# Pitch do Genus · Startup Challenge UMC 2026

## Para apresentar

1. Baixe a pasta (se vier em .zip, **extraia antes**).
2. Dê dois cliques em `Genus-Pitch.html` e abra no Chrome ou Edge.
3. Tecle `F` para tela cheia.

Não precisa de internet, instalação nem dos outros arquivos: o HTML leva tudo dentro dele.
O visualizador do Drive e do GitHub não executa a apresentação; é preciso baixar o arquivo.
Se o computador do evento não deixar abrir o HTML, use `Genus-Pitch-passo-a-passo.pdf` (uma página por clique).

## Arquivos

| Item | Para quê |
|---|---|
| `Genus-Pitch.html` | A apresentação |
| `Genus-Pitch-passo-a-passo.pdf` | Reserva, sem os movimentos |
| `Genus-Pitch-perguntas-da-banca.pdf` | Respostas de apoio (no HTML: tecla `Q`) |
| `roteiro-de-cliques.md` | A fala, clique a clique |
| `src/` | Fonte dos slides, estilos, animações, mídia, fontes e logo |
| `originais/` | Fotos e logo originais, usados por `src/photos.py` |

## No palco

| Tecla | Ação |
|---|---|
| `→`, espaço, PageDown ou clique | avançar |
| `←`, PageUp ou botão direito | voltar |
| `F` | tela cheia |
| `N` | janela do apresentador (fala atual, próxima e cronômetro). Use com a tela estendida |
| `B` | tela preta |
| `Q`, depois `1` a `6` | perguntas da banca; `Esc` volta |
| `Home` | recomeçar e zerar o cronômetro |

Ensaie com o passador: são 86 cliques em cerca de 5min30.

## Antes de apresentar

- Os preços dos módulos são **proposta**; a cobrança por módulo ainda não existe no sistema.
- A meta de 30 clientes só vale se o time assumir.
- "Em regra, o funcionário" (pergunta 5 da banca) ainda depende de confirmação com o advogado.
- A foto da prova de vida é de banco de imagens: confirme a licença de uso.
- Aqueça o sistema com uma ou duas batidas antes de qualquer demonstração ao vivo.

## Editar e gerar de novo (opcional)

O texto dos slides e da fala está em `src/slides.py`. Rode os comandos na raiz desta pasta.

Gerar o HTML (precisa de Python e Pillow):

```powershell
py -3 -m pip install Pillow
```

```powershell
py -3 src/build.py
```

Gerar os PDFs (precisa de Node):

```powershell
npm install
```

```powershell
npx playwright install chromium
```

```powershell
node src/render.cjs frames
```

```powershell
py -3 src/pdf.py frames
```

Trocar fotos ou logo (precisa de `py -3 -m pip install -r requirements.txt` e do modelo InsightFace `buffalo_l`, baixado no primeiro uso):

```powershell
py -3 src/photos.py originais
```

## Privacidade

A pasta tem fotos e RGMs do time, a mensagem e o logo do cliente e uma foto de banco de imagens. Se for para o GitHub, use um repositório **privado**.
