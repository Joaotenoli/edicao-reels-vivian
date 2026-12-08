# Edição de Reels da Vivian

Skill do Claude para editar os Reels da série de livros no mesmo padrão do episódio 3 (René Girard), mais os efeitos sonoros e os scripts usados.

## O que tem aqui

```
skills/edicao-reels-vivian/
├── SKILL.md                         o processo inteiro, passo a passo
├── sons/                            efeitos sonoros do CapCut usados nos vídeos
│   ├── clique.mp3                   quando uma foto aparece
│   ├── digitando.mp3                quando um título é digitado
│   ├── obturador.mp3                só em troca de câmera
│   ├── ui.mp3                       animação de interface
│   ├── magia-revelacao.mp3          depois de uma revelação
│   └── whoosh.mp3                   zoom rápido
├── references/
│   ├── exemplo-rene-girard.md       tempos e posições do vídeo aprovado
│   └── sons-capcut.md               como trazer sons novos do CapCut
└── scripts/
    ├── baixar_pinterest.sh          baixa imagens do Pinterest e monta a folha de contato
    ├── folha_contato.py             grade para comparar opções de imagem
    ├── extrair_sons_capcut.py       copia os sons usados num projeto do CapCut
    └── alinhar_audio.py             confere se dois brutos são a mesma gravação
dist/edicao-reels-vivian.zip         a skill pronta para instalar
```

## Como instalar

**No Claude Code ou no app do Claude no Mac (aba Code):**

```bash
git clone https://github.com/Joaotenoli/edicao-reels-vivian.git
cp -R edicao-reels-vivian/skills/edicao-reels-vivian ~/.claude/skills/
```

**No claude.ai ou no app do Claude (Configurações → Capacidades → Skills):** envie o arquivo `dist/edicao-reels-vivian.zip`.

## O que mais precisa

- [Palmier Pro](https://palmier.ai) conectado ao Claude. A edição é feita nele.
- CapCut no Mac, só para trazer sons novos.
- `ffmpeg` e Python 3 com `numpy` e `pillow`, para os scripts: `pip install numpy pillow`.

## Como usar

Mande o bruto **sem legenda** e peça, por exemplo: "edita esse episódio no padrão da Vivian". O Claude segue o `SKILL.md`:

1. acelera 1,15x;
2. busca imagens no Pinterest pela fala;
3. coloca os títulos com digitação e a legenda no peito;
4. aplica os sons com as regras e faz zooms lentos;
5. exporta em ProRes e MP4 na qualidade máxima.

## Aviso sobre os sons

Os arquivos de `sons/` vieram da biblioteca do CapCut. Use só nos vídeos deste projeto e não redistribua fora dele.
