\# DESAFIO TECNICO EDROM



Estado: Desafios 1, 2 e 3 feitos. Desafios 4 e 5: nao iniciados.





Como rodar:



&#x20;   pip install -r requirements.txt

&#x20;   python conferir.py 1        (ou 2, 3)



Pastas:

\- modelos/      solucoes dos desafios (desafio1\_bola.py, desafio2\_queda.py,

&#x20;               desafio3\_maquina.py)

\- graficos/     graficos (.png) e o codigo que os gerou

\- analises/     scripts que imprimem tabelas e testes (robustez, casos extras)

\- referencia/   copia da regra original do desafio 2, usada nas comparacoes

\- dados/        CSVs do kit



Os scripts rodam a partir da raiz do projeto, por exemplo:

&#x20;   python graficos\\comparar\_queda.py

&#x20;   python analises\\testa\_robustez.py





\# DESAFIO 1: INTERPRETADOR DA BOLA -------------------------------------------------------------------------------------------------------







&#x20;   Versao            bola\_vista   lado    perto   erro distancia

&#x20;   Kit (baseline)      96,0%      97,3%   58,1%   nao implementada

&#x20;   Final               99,4%      98,8%   98,4%   0,14 m



Decisoes:



1\. Geometria no lugar de limiares chutados.

&#x20;  O "perto" do kit (caixa maior que 40x40 px) equivalia a cerca de 1,5 m,

&#x20;  mas nos dados "perto" é ate 0,5 m. Passei a calcular o angulo (lado) e a

&#x20;  distancia pelo tamanho da caixa (camera 70 graus, 0,45 m do chao, bola de

&#x20;  0,14 m). A correcao pela altura da camera faz sentido porque o enunciado

&#x20;  diz que a cabeca mantem a bola no meio da imagem. "Perto": 58,1% -> 98,4%.



2\. Espera sem deteccao: de 20 para 3 quadros.

&#x20;  Variei de 0 a 40 (graficos/desafio1\_espera.png). Cada quadro extra custa

&#x20;  cerca de 0,2 ponto de bola\_vista. O otimo era 1 quadro (99,7%); escolhi 3

&#x20;  (99,4%) para tolerar falhas um pouco mais longas.



3\. Protecao de entrada: deteccao com caixa vazia, NaN ou sem tamanho conta

&#x20;  como falha do detector. Sem isso, largura zero causaria divisao por zero e

&#x20;  travaria o programa em dados que nao vi. Nao muda nenhum numero do kit.



4\. Decisao: manter as caixas impossiveis (ver "Onde falha").



Erro x distancia (graficos/desafio1\_erro\_distancia.png):

erro medio de cerca de 2,5 cm ate 1 m e de 0,32 m entre 3 e 4 m. Longe, a

bola ocupa poucos pixels (15 a 20 px) e a distancia e inversamente

proporcional ao tamanho, entao 1 pixel de erro pesa muito mais. E um limite

fisico da camera.



Onde falha:

\- Acima de 3 m (limite fisico acima).

\- Episodio 5, t = 15,1 a 29,9 s: 47 quadros com caixa que nao cabe na imagem

&#x20; (x\_max ate 1259,6; nos outros episodios, no maximo 626,9). A equipe da

&#x20; EDROM informou (conversa, nao esta no PDF) que a resolucao e sempre 640x480;

&#x20; portanto sao saidas invalidas do detector. Elas causam os maiores erros de

&#x20; distancia (0,5 a 0,95 m entre 1,0 e 1,6 m, a linha diagonal do grafico).

\- Decisao: mantive essas caixas, sem tratamento. A unica tentativa de

&#x20; descarta-las (com espera de 20 quadros, junto com a troca da altura da

&#x20; camera) piorou lado (98,8% -> 93,6%) e bola\_vista (96,0% -> 93,4%). NAO

&#x20; repeti o teste com a configuracao final (espera 3). Limitacao conhecida.



Premissas e quando quebram:

\- Imagem 640x480, no Episodio 5, t = 15,1 a 29,9 s: 47 quadros com caixa fora da imagem (x\_max

&#x20; ate 1259,6; nos outros episodios, no maximo 626,9) e razao largura/altura

&#x20; de cerca de 1,33 (normal: 1,0). Hipotese: o detector usou uma imagem de

&#x20; 1280x720 nesse trecho (2x na horizontal, 1,5x na vertical). E inferencia

&#x20; minha; o enunciado diz 640x480 e posteriormente vocês me disseram para considerar o do enunciado no emial.  

\- Falhas do detector curtas (espera 3): rajadas longas fazem bola\_vista

&#x20; piscar.

\- Caixa justa em volta da bola.



\# DESAFIO 2: INTERPRETADOR DE QUEDA ------------------------------------------------------------------------------------------------------





&#x20;   Versao            acerto   quedas                   atraso    alarmes falsos

&#x20;   Kit (baseline)     93,6%   6/6 (lado errado em 1)   +0,26 s   0

&#x20;   Final              95,5%   6/6 (lado errado em 1)   +0,10 s   0



Decisoes:



1\. Angulo de inclinacao no lugar de "|ax| > 6 m/s2".

&#x20;  O kit so olha ax e exige 20 leituras seguidas (0,4 s): o atraso vem dessa

&#x20;  espera (cai 0,02 s por amostra a menos), mas com menos amostras um esbarrao

&#x20;  vira "queda". Um tombo faz az cair para perto de zero; um esbarrao curto

&#x20;  nao. Uso atan2(-ax, az): entra em queda acima de 60 graus.

&#x20;  Escolhi 60 pela MARGEM: com o robo em pe andando, o angulo chega no maximo a 28,5 graus (analises/testa\_robustez.py),

&#x20;  30 graus abaixo do limite, ao custo de +0,10 s. Um limite menor (ex. 45) detectaria cerca de 0,09 s antes com menos margem, Porem                 por uma analise de risco: alarme falso pesa mais que atraso, mantive 60.

&#x20;



2\. Histerese: entra em queda a 60 graus, sai a 20 graus.

&#x20;  O rotulo so termina quando o robo acaba de levantar (angulo de 5 a 23

&#x20;  graus no fim das quedas). Sair aos 60 deixava o acerto em 93,1%; saindo aos

&#x20;  20, 95,6%. Escolhi 20 e nao 5 (96,6%) porque o robo pode terminar de

&#x20;  levantar levemente inclinado e ficaria preso em "caido". Custo: \~0,5 ponto.



3\. Persistencia de 0,10 s, em segundos (nao em leituras).

&#x20;  Nao depende de a IMU ser 50 Hz. O valor 0,10 s e escolha de prudencia (o

&#x20;  ruido nao decide o valor), nao de otimizacao. Custa +0,04 s em relacao a

&#x20;  0,06 s.



Entregavel: graficos/desafio2\_comparacao.png (tempo para detectar x alarmes

falsos; o kit varia AMOSTRAS, o angulo varia o limite de entrada).

\- Kit: so reduz os alarmes com 20 ou mais amostras (+0,26 s), e esbarroes de

&#x20; 1 s ainda o enganam (27 de 29 com 20 amostras).

\- Angulo: entre 55 e 60 graus, 0 alarmes com +0,07 a +0,10 s. Em 50 graus

&#x20; ou menos os alarmes disparam (nos esbarroes simulados de +12 m/s2).



Confiabilidade da curva:

\- Sao so 6 quedas em 3 episodios.

\- Os dados do kit nao tem alarme falso nenhum: o kit da 0 alarmes com

&#x20; qualquer AMOSTRAS de 1 a 30. Por isso a curva usa esbarroes que EU

&#x20; simulei (pulso de +8 ou +12 m/s2 em ax, por 0,4 ou 1,0 s, com az

&#x20; inalterado). Isso favorece o angulo por construcao, e o ponto onde a curva

&#x20; "quebra" depende dessas escolhas (mudou quando a persistencia passou de

&#x20; 0,06 para 0,10 s). Serve para comparar regras, nao para medir o robo real.



Robustez (analises/testa\_robustez.py):

\- Taxa 50 / 25 / 10 Hz: acerto e alarmes iguais; o atraso sobe (+0,06 / +0,08

&#x20; / +0,10 s com persistencia 0,06 s): limitado pelo intervalo entre leituras.

\- Ruido branco ate 3 m/s2: 0 alarmes, 6/6 quedas. Em 5 m/s2, \~0,2 alarme por

&#x20; repeticao. O acerto por leitura cai com o ruido (95,6% -> 93,9% em 3 m/s2);

&#x20; hipotese nao testada: a saida aceita 1 unica leitura abaixo de 20 graus.



Onde falha e premissas:

\- Queda do ep. 3 (t = 40,34 s): rotulada caido\_costas, mas ax (-9,67) e gy

&#x20; (+74) sao iguais as quedas para frente. Pela fisica, ax negativo e tombo

&#x20; para frente. Nao ajustei o codigo a esse rotulo; ele custa 243 leituras

&#x20; (teto de acerto \~97,1%). Pode ser erro de rotulo ou caso intencional.

&#x20; \[PREENCHER se a equipe respondeu]

\- Se o robo terminar de levantar a mais de 20 graus, fica preso em "caido"

&#x20; (nao ha tempo maximo).

\- O angulo vem so do acelerometro (aproximado durante o tombo rapido); nao

&#x20; uso o giroscopio.

\- Premissas: eixos do enunciado (x frente, z cima, az \~ +9,8 em pe); IMU fixa

&#x20; no tronco.



Pendente: curva atraso x alarmes falsos so com dados reais (variando a

persistencia com um limite baixo), sem esbarroes simulados.





\# DESAFIO 3: MAQUINA DE ESTADOS ----------------------------------------------------------------------------------------------------------





Resultado: kit (sempre "parar") 17,0% dos passos; final 100,0% (460 de 460 nos

5 cenarios) + 9 casos extras (analises/testa\_extras.py).



Tipo escolhido: maquina de estados HIERARQUICA (HFSM) com dois grupos.



&#x20;   RECUPERACAO (prioridade maxima)     NORMAL

&#x20;     levantando\_frente                   procurando

&#x20;     levantando\_costas                   andando

&#x20;     esperando (1,5 s parado)            parado



cenário 1 (bola visível e longe, depois chega perto): OK

cenário 2 (bola some por 4 s e volta): OK

cenário 3 (queda de frente durante a caminhada): OK

cenário 4 (queda de costas durante a busca): OK

cenário 5 (depois de levantar, a bola já está visível): OK

passos corretos: 100.0%



\- Regra do grupo: queda != em\_pe leva a RECUPERACAO a partir de qualquer

&#x20; estado. Esta escrita uma vez so.

\- Dentro de RECUPERACAO: ao voltar a ficar em pe entra em "esperando" e anota

&#x20; o instante (acao de entrada); depois de 1,5 s sai para NORMAL.

\- Dentro de NORMAL: sem bola -> procurar; bola perto -> parar; senao andar.

\- A espera usa o tempo t recebido (nao a contagem de passos).



Por que HFSM e nao as outras:

\- FSM simples: serviria (sao \~6 estados), mas a regra da queda atravessa todos

&#x20; os estados e teria de ser repetida ou virar um atalho no codigo.

\- Arvore de comportamento: exagero para tao poucos comportamentos.

\- HFSM: a queda vira uma regra do grupo; novos comportamentos entram no grupo

&#x20; certo e herdam as regras. Custo: mais conceitos que uma FSM plana.

\- Verifiquei que a HFSM se comporta igual a versao plana (60.000 passos

&#x20; aleatorios, 0 diferencas): a escolha e de organizacao, nao de resultado.



Decisoes minhas onde o kit nao diz nada:

\- Bola "perto" mas nao vista: procurar (nao da para estar perto do que nao se

&#x20; ve).

\- Cair de novo durante a espera: a contagem de 1,5 s recomeca ao ficar em pe.

\- Se o tempo volta para tras (novo cenario), a maquina recomeca do zero.



Se pedirem mais dois comportamentos: entram como estados novos no grupo

NORMAL e so preciso decidir a prioridade deles em \_dentro\_do\_normal. Um

comportamento que interrompe tudo (ex. bateria baixa) ganha uma regra no nivel

do grupo, ao lado da queda.



O que a maquina nao trata bem:

\- O "lado" nao tem efeito: nao ha acao de virar.

\- Sem histerese em "perto": se oscilar na fronteira, alterna andar e parar.

\- Depende da qualidade das entradas (desafios 1 e 2) e a contagem de 1,5 s so

&#x20; comeca quando o desafio 2 declara em\_pe.

\- Nao ha tempo maximo em "levantar".

\- 100% nos cenarios do kit nao prova nada: os 5 cenarios sao as regras que li

&#x20; para escrever a maquina; por isso os 9 casos extras.





\# DESAFIOS 4 E 5



Nao iniciados.





\# DIARIO DE USO DE IA



Usei o IA para a criação do codigos .



\- Aceitei, depois de medir: geometria da camera; altura de 0,45 m (a IA

&#x20; estimou 0,44 m, conferi no enunciado e usei o oficial, mesmo com resultado

&#x20; um pouco pior); angulo de inclinacao no desafio 2; persistencia em segundos.



\- Rejeitei (desafio 1): descartar as caixas fora de 640x480. Piorou lado

&#x20; (98,8% -> 93,6%) e bola\_vista (96,0% -> 93,4%). Revertido; a tentativa

&#x20; continua no historico do Git.



\- Divergi da IA: ela recomendou limite de saida de 15 graus no desafio 2; usei

&#x20; 20 por seguranca. Ela recomendou FSM em dois grupos no desafio 3; decidi pela

&#x20; HFSM. Mantive as caixas impossiveis do desafio 1 sem tratamento, embora ela

&#x20; sugerisse repetir o teste.



\- Erros da IA que a conferencia revelou: propos duas mudancas de uma vez (nao

&#x20; dava para isolar o efeito, entao medi cada uma separada); previu que lado e

&#x20; perto sofreriam com a espera, mas so perto sofreu; achou que o ruido

&#x20; decidiria a persistencia, e nao decidiu; o erro medio de 0,09 m apos o

&#x20; descarte parecia melhor, mas so cobria 94% dos quadros; justificou os 60

&#x20; graus do desafio 2 como "definicao do enunciado".

\- Os esbarroes simulados do desafio 2 foram ideia da IA e sao premissa, nao

&#x20; dado, porem permiti, pois acho que eles fazem sentido.



\- Minha contribuicao: levantei a hipotese de que o estado desatualizado

&#x20; prejudicava o sistema, decidi reverter o descarte, exigi um teste por vez e

&#x20; que nada fosse ajustado so ao kit.





\# O QUE MAIS VOCE ENCONTROU?



\- Episodio 5 do bola.csv: 47 quadros com caixa fora da imagem (ver desafio 1).

&#x20; Minha hipotese inicial (imagem de 1280x720) foi descartada quando a equipe

&#x20; informou que a resolucao e sempre 640x480.



\- Queda do episodio 3 do queda.csv com rotulo incoerente com a fisica (ver

&#x20; desafio 2).



\- Os dados do kit do desafio 2 nao tem nenhum alarme falso, entao a regra do

&#x20; kit parece perfeita ali; as comparacoes dependem de esbarroes simulados.



\- Com o robo em pe, o angulo de inclinacao chega no maximo a 28,5 graus: ha

&#x20; muita margem ate os 60.



\- O erro medio pode enganar: excluir quadros dificeis melhora o numero sem

&#x20; melhorar a solucao. Comparo sempre com a cobertura.



\- O detector de bola perde cerca de 5% dos quadros com a bola visivel (729

&#x20; deteccoes em 767).



\- A espera de 20 quadros do kit era grande demais(custava cerca de 3,7 pontos de bola\_vista contra 1 quadro), reduzi para 3 quadros, acho que menos que isso não é seguro .

