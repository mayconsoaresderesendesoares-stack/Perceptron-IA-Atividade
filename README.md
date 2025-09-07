# Perceptron-IA-Atividade
 "Atividade prática de Perceptron para a disciplina de IA."
1-Conceito do Perceptron:
O que é um Perceptron? É o modelo mais simples de uma rede neural. Pense nele como uma "célula" digital que recebe várias informações (entradas), as pesa, soma e decide se vai "disparar" ou não (dar uma saída de 1 ou 0). Ele imita um neurônio biológico.

Qual a sua importância histórica? O Perceptron foi um dos primeiros modelos que mostrou que era possível criar uma máquina capaz de "aprender" a tomar decisões. Ele abriu o caminho para a área da Inteligência Artificial que hoje chamamos de Deep Learning (Aprendizagem Profunda).
2. Funcionamento
O que significa ser um classificador linear? Significa que ele só consegue separar dados que podem ser divididos por uma linha reta. Imagine que você tem pontos azuis e vermelhos em um gráfico. O Perceptron só consegue classificar corretamente se você puder desenhar uma única linha para separar os azuis dos vermelhos.
A principal limitação é que ele não funciona com dados que não podem ser separados por uma linha reta. O exemplo clássico é o problema "XOR", onde os dados não são lineares. Para esses problemas, modelos mais complexos, com mais camadas de neurônios, são necessários.

3 O Código
Bom o código que eu executei não tem um processo de treinamento ele apenas calcula a saída para valores já definidos.
Aplicação prática
Exemplo real: O Perceptron pode ser usado para tarefas de classificação binária simples. Um bom exemplo é um filtro de spam de e-mail.

Justificativa: Você pode treinar um Perceptron para analisar e-mails e decidir se eles são "spam" (saída 1) ou "não-spam" (saída 0). As entradas poderiam ser a presença de certas palavras-chave (como "oferta", "ganhou", "grátis") e os pesos seriam ajustados para dar mais importância às palavras que aparecem com mais frequência em e-mails de spam.
