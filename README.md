# FRAGON • Estúdio de edição para Codex

Crie um editor personalizado a partir de vídeos de referência, brutos e decisões da sua marca. O kit reúne 33 skills de vídeo do acervo e uma nova skill de direção, 15 formatos, 15 comandos de produção e 24 perguntas para orientar a implementação.

## Cole isto no Codex

```text
Implemente essa arquitetura no Codex. Leia o PROMPT.txt e conduza a entrevista antes de editar.
https://github.com/dylanfragon/fragon-video-skills
https://raw.githubusercontent.com/dylanfragon/fragon-video-skills/main/PROMPT.txt
```

[Guia em PDF](Guia.pdf) • [Prompt completo](PROMPT.txt) • [Baixar kit](https://github.com/dylanfragon/fragon-video-skills/archive/refs/heads/main.zip) • [Catálogo e licenças](CATALOGO.md)

## O que acontece depois

1. O Codex confere a máquina, prepara o projeto e entrevista você em blocos de três perguntas. Indique a pasta de referências do Drive ou arquivos locais. As mídias continuam privadas.
2. O editor compara as referências por tempo, registra as escolhas em privado/IDENTIDADE.md e monta a fala a partir das melhores tomadas.
3. Você recebe o piloto antes de fechar o estilo da série. A entrega inclui revisão do arquivo exato e pendências explícitas. Publicação e serviços pagos dependem de autorização separada.

## Instalação local

Use Python 3.9 ou posterior. Extraia o ZIP ou clone o repositório. Revise o instalador antes de executá-lo no diretório do kit. Use uma pasta nova e privada para cada marca.

```sh
git clone https://github.com/dylanfragon/fragon-video-skills.git
cd fragon-video-skills
python instalar.py "../Meu Estudio"
python instalar.py "../Meu Estudio" --verificar
```

No Windows, use py se esse for o iniciador disponível. Em macOS ou Linux use python3 quando necessário. Abra Meu Estudio como projeto no Codex. Peça “Use fragon-video e inicie minha entrevista”. Caso a sessão não detecte as skills, abra uma nova sessão nesse projeto ou peça a leitura direta de .agents/skills/fragon-video/SKILL.md.

* Padrão com internet. 32 skills, sendo 2 de projeto, 18 em pacotes locais e 12 do Remotion por download fixado com verificação de integridade.
* Com `--offline`, 20 skills. Execute novamente sem essa opção para adicionar as 12 do Remotion.
* Com `--muapi`, adicione a integração opcional sem executar a API. Com `--onetake-licenciado`, baixe OneTake somente para uso autorizado. Juntas as opções completam 34 skills. Repita as mesmas opções com `--verificar`.
* Se houver conflito, o instalador preserva arquivos existentes e informa a pendência. Para uma atualização com diferenças, instale numa nova pasta e compare os manuais. Preserve o perfil privado. A verificação com internet repete o download para conferir os conteúdos.

## Onde fica cada coisa

| Caminho no projeto instalado | Conteúdo |
| :--- | :--- |
| AGENTS.md | Prioridades e modo de trabalho |
| .agents/skills/ | Instruções e recursos das skills |
| estudio/ | Guias, comandos, catálogo e verificador |
| privado/ | Respostas, links, arquivos, pilotos e revisões por episódio |

Consulte [entrevista](PERGUNTAS.md), [direção por formato](FORMATOS.md), [prompts de produção](PROMPTS.md) e [modelos](modelos/). O .gitignore local ajuda a evitar que arquivos novos de privado/ entrem no Git. Use uma pasta privada sem sincronização pública. Não armazene senhas ou tokens.

## Conferência de um master

Com FFmpeg e FFprobe no PATH, execute na pasta de trabalho criada pelo instalador.

```sh
python estudio/revisar.py "privado/07_masters/001_Titulo_v01.mp4" --formato 9:16 --max-mb 1000
```

O relatório identifica o arquivo por SHA256, decodifica áudio e vídeo e acusa divergências. Arquivos mudos intencionais aceitam `--sem-audio`. Repita a revisão editorial em reprodução integral sempre que o master mudar. O script não certifica percepção de cor, Dolby Vision, licenças, qualidade narrativa ou frases repetidas.

## Limites do kit

O instalador usa a biblioteca padrão do Python e não executa os scripts recebidos. Leia as dependências da skill escolhida. Não estão incluídos executáveis, licenças comerciais, contas, plug-ins, mídia de clientes, vozes, trilhas ou acesso automático ao Drive. Os ZIPs preservam materiais de terceiros com suas licenças. O catálogo identifica integrações e recursos opcionais. Não use materiais privados da FRAGON como se fossem da sua marca.
