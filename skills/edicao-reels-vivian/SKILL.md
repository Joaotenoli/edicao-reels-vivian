---
name: edicao-reels-vivian
description: Edita Reels verticais de fala para a câmera da Vivian (série sobre livros, como "A Morte de Ivan Ilitch") no Palmier, com qualidade máxima. Cobre imagens do Pinterest no tempo da fala, títulos em fonte nativa do Instagram, legenda no peito, efeitos sonoros do CapCut com regra para cada um, aceleração leve, zooms lentos e exportação em ProRes e MP4. Use quando pedirem para editar, ajustar, legendar, colocar sons ou imagens, ou exportar um vídeo da Vivian, ou falarem em "episódio", "série", "edita igual ao do René Girard".
---

# Edição de Reels da Vivian

Padrão aprovado no episódio 3 da série sobre "A Morte de Ivan Ilitch" (vídeo do René Girard), em dezembro de 2026. O exemplo completo, com os tempos de cada elemento, está em `references/exemplo-rene-girard.md`.

## Regras que não mudam

1. **Editar no Palmier, nunca re-encodar com ffmpeg.** O vídeo não pode perder qualidade.
2. **Exportar sempre dois arquivos**, em Match Timeline (mesma resolução do bruto, 1440x2560): ProRes (`.mov`, qualidade máxima) e H.264 (`.mp4`, para postar). Exportar um de cada vez e conferir com `ffprobe` (codec, resolução e número de quadros).
3. **Pedir o bruto sem legenda.** Se a legenda vier gravada no vídeo, não dá para mudar de lugar. Com o bruto limpo, a legenda é gerada no Palmier.
4. **Conteúdo não é aula.** Nada de card de dicionário ou quadro explicando conceito.
5. **Trabalhar em segundo plano.** Usar as ferramentas do Palmier (MCP) e não controlar a tela de quem está editando.
6. **Olhar antes de entregar.** `inspect_timeline` ou `capture_frame` em cada imagem, título e trecho de legenda, e depois conferir quadros do arquivo exportado.

## Projeto

- Palmier, 9:16, 30 fps, 2K (1440x2560).
- Importar o bruto e as imagens com `import_media` (pasta inteira de uma vez).
- Posições são normalizadas: 0 é o topo e 1 é a base da tela.

## Ordem de trabalho

1. `get_timeline` e `get_transcript` para achar a deixa de cada imagem e título.
2. Velocidade (seção 1) antes de posicionar qualquer coisa, porque muda todos os tempos.
3. Imagens, títulos, legenda, sons e zooms, nessa ordem.
4. Conferir quadros, exportar e conferir os arquivos.

## 1. Velocidade

- Acelerar de leve para não ficar arrastado: **1,15x** no vídeo todo (aprovado; 1,08x ainda pareceu lento).
- Se algum trecho já estiver acelerado, multiplicar (ex.: trecho em 1,2x vira 1,38x).
- Depois de mudar a velocidade, encostar os clipes (`move_clips`) para não sobrar buraco preto e reposicionar tudo que estava em cima.

## 2. Imagens (inserções)

- **Fonte:** Pinterest, escolhidas pela transcrição. A imagem tem que deixar a ideia clara na hora.
- **Fotos de ambiente:** 100% reais, nada com cara de IA (descartar as que têm marca d'água do Gemini, a estrelinha no canto). O assunto tem que ser o foco: numa estante, a estante, e não a janela.
- **Ideias abstratas:** ilustração simples e direta. Para "igual a todo mundo", uma multidão de bonecos idênticos em preto e branco funcionou melhor do que foto de casas iguais.
- **Resolução:** baixar o original (`i.pinimg.com/originals/...`). Se vier pequena (menos de 700 px), buscar outra versão da mesma imagem.
- **Posição:** centralizada, logo abaixo da legenda: `centerX 0.5`, `centerY 0.75`, altura `0.3`, largura pela proporção da imagem (largura = 0.3 × 2560 × proporção ÷ 1440).
- **Cantos arredondados:** `edgeRounding` entre 0.09 e 0.1.
- **Duração:** entra na palavra que cita o objeto e fica de 1,5 a 2,5 segundos. Sequências rápidas (cortinas, móveis, tapetes) trocam no ritmo de cada palavra.
- Para comparar opções: `scripts/baixar_pinterest.sh` baixa e monta uma folha de contato com `scripts/folha_contato.py`.

## 3. Títulos (fonte nativa do Instagram)

- Fonte `SFPro-Bold` (PostScript), branca, tamanho 40, `bold: true`.
- Sombra preta, opacidade 0.8, blur 10, deslocamento Y +3.
- Em cima da cabeça: `centerY 0.11` (uma linha) ou `0.12` (duas linhas).
- Sempre em maiúsculas: "EPISÓDIO 3", "A PERGUNTA DE HOJE", "ME CONTA NOS\nCOMENTÁRIOS".
- **Digitação:** dividir cada título em dois clipes de texto. O primeiro dura 22 a 28 quadros, com a animação `typewriter`. O segundo vai até o fim, sem animação, com o mesmo estilo e a mesma caixa.
  - Ajustar a largura da caixa ao texto (por exemplo, 0.37 para "EPISÓDIO 3" e 0.8 para "A PERGUNTA DE HOJE"). Caixa larga demais faz a digitação começar na borda esquerda da tela, e estreita demais quebra a linha.
  - Título de duas linhas: alinhamento `left` nos dois clipes, para o texto não pular quando a digitação termina.
- Cada clipe de texto que se sobrepõe a outro vai numa trilha própria (no mesmo trilho, um apaga o outro).

## 4. Legenda

- Gerar com `add_captions` (`language: pt-BR`, `maxWords: 4`) sobre a trilha de áudio da fala.
- Estilo: `SFPro-Bold`, tamanho 35, branca, `fontCase: mixed`, sombra preta com opacidade 0.6, blur 8 e Y +2.
- **Posição: no peito, abaixo dos ombros, como nos vídeos da Bárbara Torres.** `centerX 0.5`, `centerY 0.57`. Fica fixa no mesmo lugar do começo ao fim. Abaixo do queixo (0.45) ficou alto demais, e perto da borda de baixo atrapalha a visão do vídeo.
- Revisar o texto gerado: nomes próprios (escrever "Ivan Ilitch" como na capa do livro), palavras repetidas ("coisas coisas") e minúscula depois de vírgula. Ao corrigir um clipe, conferir se o vizinho não foi cortado.

## 5. Efeitos sonoros

Os sons ficam em `sons/` e vieram da biblioteca do CapCut. Sons gerados por código ficaram ruins e foram recusados. Para trocar ou adicionar sons, ver `references/sons-capcut.md`.

| Situação | Som | Volume | Onde entra |
|---|---|---|---|
| Foto ou imagem aparece | `clique.mp3` | 0 dB | 8 quadros antes da imagem (o clique demora 0,28 s para soar) |
| Texto sendo digitado | `digitando.mp3` (trecho 0,03 a 0,95 s) | -7 dB, fade-out de 4 quadros | junto com a animação de digitação |
| Troca de câmera ou ângulo | `obturador.mp3` | -5 dB | só nesses casos, nunca em corte seco do mesmo plano |
| Animação de interface | `ui.mp3` (até 1,2 s) | 0 dB, fade-out de 8 quadros | quando um elemento entra animado |
| Revelação importante | `magia-revelacao.mp3` | 0 dB, fade-out de 8 quadros | logo depois de revelar algo |
| Zoom rápido | `whoosh.mp3` | 0 dB | 3 quadros antes do zoom |

Regras da referência (@majusoarees), que valem para escolher o som: digitação quando algo é digitado na tela, clique quando algo aparece, obturador em corte de câmera, som de interface em animação, riser antes de algo importante, whoosh em zoom de entrada ou saída e hit depois de uma revelação.

Colocar os sons numa trilha de áudio própria. Se dois se sobrepuserem, usar uma segunda trilha.

## 6. Zooms lentos

- Dois ou três por vídeo, para dar dinamismo, nunca no fim.
- Ampliar de 1.0 para 1.06 em uns 5 segundos, segurar e voltar para 1.0 em uns 4 segundos.
- `set_keyframes` no clipe do bruto: `scale` `[quadro, 1.06, 1.06]` e `position` `[quadro, -0.03, -0.03]` (o canto superior esquerdo anda metade do aumento).
- Os quadros são relativos ao clipe. Quando a velocidade mudar, refazer os keyframes.
- A legenda fica em trilha própria e não acompanha o zoom.

## 7. Exportar e conferir

```
export_project codec=ProRes resolution="Match Timeline" outputPath=".../<nome> - final.mov"
export_project codec=H.264  resolution="Match Timeline" outputPath=".../<nome> - final.mp4"
```

- Esperar os dois terminarem (o MP4 entra na fila depois do ProRes).
- `ffprobe -count_packets` nos dois arquivos: mesmo codec esperado, 1440x2560 e o mesmo número de quadros da timeline.
- Volume máximo abaixo de 0 dB (`ffmpeg -af volumedetect`).
- Extrair 4 ou 5 quadros do MP4 (imagem, título, legenda) e olhar.
- Versões antigas vão para o Lixo, nunca apagar direto.

## Problemas já resolvidos

- **Legenda sobreposta gravada no bruto:** cobrir com um recorte da legenda limpa do quadro seguinte (imagem opaca + `edgeSoftness` 0.12). Melhor ainda é pedir o bruto sem legenda.
- **Bruto novo da mesma gravação:** conferir se o áudio bate (`scripts/alinhar_audio.py`). Se o atraso for 0, trocar a mídia com `swap_clip_media` nos clipes do bruto e manter toda a edição.
- **Texto do Palmier grande demais:** o tamanho em "pontos de canvas" sai cerca de 2x. Títulos ficam bem em 40, legenda em 35 e frase de destaque em 33.
