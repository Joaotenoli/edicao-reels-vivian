# Trocar ou adicionar sons do CapCut

Os sons da biblioteca do CapCut só baixam para o computador quando alguém os usa dentro do app. Não existe API oficial para baixá-los por fora. O caminho que funciona:

1. **No CapCut (pessoa):** criar um projeto, ir em Áudio → Efeitos sonoros, procurar o som ("typing", "click", "camera shutter", "UI", "riser", "whoosh", "hit") e arrastar para a linha do tempo, em qualquer lugar. Voltar para a tela inicial, para o CapCut salvar.
2. **No terminal (Claude):** rodar o script para ler o projeto e copiar os sons:

   ```bash
   python3 scripts/extrair_sons_capcut.py --saida sons-novos
   ```

   Sem `--projeto`, ele usa o projeto mais recente do CapCut. O script lê o `draft_info.json` do projeto, que no CapCut 9.x para Mac é um JSON aberto, e copia cada som (`materials.audios[].path`) com o nome que ele tem no CapCut.
3. Renomear os arquivos com nomes simples (`hit.mp3`, `riser.mp3`) e importar no Palmier com `import_media`.

Pasta dos projetos do CapCut no Mac:
`~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`

Os sons baixados ficam em:
`~/Library/Containers/com.lemon.lvoverseas/Data/Movies/CapCut/User Data/Cache/music/`

Os sons desta pasta são da biblioteca do CapCut. Use só nos vídeos do projeto e não redistribua fora dele.
