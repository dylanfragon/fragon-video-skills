# Comandos para o Codex

Cole um bloco por etapa ou use o prompt de implementação para coordenar a sequência. Troque os campos entre colchetes pelos materiais reais. Cada instrução deve deixar um arquivo ou uma decisão verificável.

## 01  Configurar uma série
Ative fragon-video. Leia o perfil desta série. Faça a primeira rodada de PERGUNTAS.md e percorra as demais sem repetir informações. Crie uma tabela com preferência, evidência, teste proposto e estado. Deixe explícito o que ainda depende de escolha.

## 02  Ler o Drive
Abra [pasta autorizada] em modo de leitura. Identifique referências, brutos e aprovados por nome e duração. Teste os arquivos necessários com áudio. Informe o que abriu, o que só permite ver a miniatura e o que não tem acesso. Use uma cópia local autorizada se for preciso. Não mude as permissões.

## 03  Comparar referências
Assista e ouça [A] e [B] integralmente. Anote os tempos das viradas, a primeira palavra, o que já está visível nesse instante e o momento em que a imagem sai. Compare três trechos equivalentes, um no início, outro no meio e outro no fim. Preencha referencias.csv e defina o que aproveitar de cada uma sem presumir a ferramenta usada.

## 04  Preparar roteiro e voz
Transcreva [bruto] no idioma original com tempos. Sinalize palavras incertas. Se eu pedir tradução, preserve gancho, exemplos, ordem e desfecho. Para teleprompter, divida por unidades de respiração. Para narração autorizada, teste uma frase longa, uma pergunta e um nome antes da sessão completa. Não acelere uma pista já processada.

## 05  Escolher tomadas
Ouça o bruto inteiro e agrupe versões da mesma frase em tomadas.csv. Escolha por clareza e intenção. Marque reinícios no meio da tomada. Preserve repetições retóricas. Volte dois segundos antes e dois depois de cada emenda. Entregue uma faixa de fala contínua e uma lista dos trechos removidos com motivo.

## 06  Dirigir o gancho
Monte [15 a 20 segundos] com movimento no primeiro quadro, voz limpa, uma evidência e a primeira virada. Faça o gesto terminar antes de trocar o plano. Marque por que a imagem precisa mudar em cada instante. Se a referência exigir outra abertura, siga a preferência registrada.

## 07  Buscar inserts
A partir da voz fechada, preencha planos.csv. Para cada verbo encontre a evidência que o público precisa enxergar. Pesquise título original, ano, personagem, ação e official clip. Para fotos procure production stills, publicidade, distribuidor ou fotógrafo. Verifique contexto, URL, crédito, uso permitido, dimensão nativa e tempos em fontes.csv. Se faltar licença, use uma alternativa autorizada ou marque o espaço como pendente.

## 08  Montar e animar
Use [formato]. Faça uma composição por ideia e uma evidência por item enumerado. Antecipe o gesto, acompanhe o objeto e sustente a consequência. Revise o interesse visual a cada três segundos, sem impor cortes periódicos. Alterne movimentos motivados, detalhe, pausa e reação. Retire cada insert na troca de ideia. Evite repetir material ou introduzir uma camada escura.

## 09  Sincronizar a legenda
Use a faixa final e o perfil. Valide nomes e números. Reserve a largura da frase completa antes da primeira palavra aparecer. Divida grupos longos sem encolher a fonte. Em janela de cinema, se aprovado, deixe só uma palavra maior no centro. Confira a primeira e a última sílaba e elimine duplicações entre grafismo e legenda.

## 10  Montar o som
Aplique o modo combinado. Se houver trilha, teste até três opções licenciadas no mesmo trecho com a voz real em nível comparável. Anote em som.csv a função, o ataque e a cauda dos sons. Faça a música recuar na informação decisiva. Confira mixagem em fone, alto-falante e mono quando disponíveis. Declare o que de fato ouviu.

## 11  Dirigir uma animação
Crie uma ficha para [personagem] e desenhe as poses de preparação, contato, transferência de peso e reação. Marque objeto, mão que interage, direção do olhar e continuidade entre planos. Teste a locução sobre o animatic antes de finalizar. Confira quadros intermediários, colisões, sombras, anatomia e sincronia do efeito.

## 12  Revisar o piloto
Compare o piloto exportado e a referência lado a lado em velocidade normal e depois inspecione as transições quadro a quadro. Traga os tempos em que a palavra entra cedo, o gesto é interrompido ou o som cobre a voz. Corrija e apresente o novo arquivo. Peça minha decisão sobre ritmo, legibilidade e som.

## 13  Fechar o master
Aplique o piloto aprovado ao restante sem repetir a mesma animação. Confira continuidade no meio e na conclusão. Preserve resolução, taxa de quadros e espaço de cor acordados. Compare dois testes de compressão com rosto, texto e movimento. Escolha o menor arquivo que passe na conferência visual e auditiva. Gere MP4, legendas e pistas se contratadas.

## 14  Fazer a revisão de direção
Reabra [master exato] e preencha REVISAO.md. Execute python estudio/revisar.py "[arquivo]" --formato 9:16 e ajuste a proporção para cada saída. Investigue alertas. Ouça e veja a peça do começo ao fim. Se a ferramenta só permitir amostras, declare a cobertura e mantenha a revisão pendente. Repita depois de toda correção.

## 15  Entregar e evoluir
Confirme destino, usuário e autorização. Use a sequência de três dígitos da série e mantenha o número numa revisão. Exemplo 007_Titulo_v03.mp4. Verifique tamanho, duração e reprodução após o envio. Registre o link privado, a decisão permanente e uma melhoria no próximo vídeo. Preserve originais e arquivos compartilhados. Não publique nem exclua conteúdo por padrão.
