---
name: fragon-video
description: Configura um estúdio de edição personalizado, dirige a montagem a partir de referências e revisa o vídeo exportado. Use ao implementar, editar, comparar, revisar ou entregar vídeos neste projeto.
---

# Direção e montagem

Localize a raiz que contém estudio/ e privado/. Trabalhe com um episódio por pasta. Consulte estudio/PROMPTS.md a cada fase. Abra o SKILL.md do módulo escolhido em .agents/skills/<pasta> e confira seus requisitos. Ferramentas externas e mídia citada por uma referência exigem autorização própria.

1. Leia privado/IDENTIDADE.md. Se faltarem diretrizes, entreviste em blocos de três com estudio/PERGUNTAS.md. Registre o que foi aprovado e a duração do teste. Confirme qual arquivo é bruto e qual é exemplo. Use reverse-any-video e style-sampling para separar observação e hipótese na planilha de referências.
2. Use cinematic-director para delimitar o que o espectador deve perceber na abertura, entender na virada e levar do final. Com editing-videos, escreva privado/tomadas.csv e congele a edição sonora. Escute as bordas de cada emenda. Respeite as pausas de raciocínio.
3. Escolha o formato no guia. No formato especialista, leia editor-especialista. Preencha privado/planos.csv com início, fim, prova, gesto, movimento e som. Confira a origem real da mídia e suas permissões em privado/fontes.csv. Use uma composição teste para validar recorte, voz, ritmo e texto.
4. Escolha um motor de composição compatível com a máquina. Para cortes simples prefira FFmpeg. Para animação use o módulo HyperFrames ou Remotion se disponível e adequado. Valide fontes, FPS, orientação e cor com um quadro, uma emenda e um trecho de movimento antes do render inteiro. Observe restrições especiais em estudio/CATALOGO.md.
5. Use real-sound e ffmpeg-audio-filter conforme o modo de música. Guarde pistas de voz, ambiente, efeitos e música separadas. Compare com o áudio autorizado da referência. O fato de o exemplo conter uma música não autoriza incorporá-la.
6. Após aprovação do piloto, finalize o episódio. Execute estudio/revisar.py sobre o arquivo entregue. Leia o relatório e use ffmpeg-detect ou ffmpeg-quality para investigar suspeitas. Revise a reprodução completa, lance o parecer em privado/REVISAO.md com o hash do arquivo e declare qualquer limitação. Se o MP4 mudar, repita. Só dê como entregue um arquivo que exista no destino combinado.
