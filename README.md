\# DESAFIO TECNICO EDROM



Estado: Desafios feitos: 2\\5.



DESAFIO 1 --------------------------------------------------------------------------------------------------------------------------------

Como rodar:



&#x20;   pip install -r requirements.txt

&#x20;   python conferir.py 1



Codigo em modelos/, graficos em graficos/. Scripts de analise na raiz:

explorar.py, investigar.py, investigar2.py, grafico\_desafio1.py e

testa\_espera.py.



Resultado (antes e depois):



&#x20;   Versao            bola\_vista   lado    perto   erro distancia

&#x20;   Kit (baseline)      96,0%      97,3%   58,1%   nao implementada

&#x20;   Final               99,4%      98,8%   98,4%   0,14 m



O que mudei (3 decisoes):



1\. Geometria no lugar de limiares chutados.

&#x20;  O "perto" do kit (caixa maior que 40x40 px) equivalia a cerca de 1,5 m,

&#x20;  mas nos dados "perto" e ate 0,5 m. Passei a calcular o angulo (lado) e a

&#x20;  distancia pelo tamanho da caixa (camera 70 graus, 0,45 m do chao, bola de

&#x20;  0,14 m). "Perto" foi de 58,1% para 98,4%.



2\. Espera sem deteccao: de 20 para 3 quadros.

&#x20;  Variei de 0 a 40 (graficos/desafio1\_espera.png). Cada quadro extra custa

&#x20;  cerca de 0,2 ponto de bola\_vista. O otimo era 1 quadro (99,7%); escolhi 3

&#x20;  (99,4%) para tolerar falhas um pouco mais longas.



3\. Rejeitei descartar caixas invalidas (ver Diario de IA).



Erro x distancia (graficos/desafio1\_erro\_distancia.png):

erro medio de cerca de 2,5 cm ate 1 m e de 0,32 m entre 3 e 4 m. Longe, a

bola ocupa poucos pixels (15 a 20 px) e a distancia e inversamente

proporcional ao tamanho, entao 1 pixel de erro pesa muito mais. E um limite

fisico da camera.



Onde falha: distancias acima de 3 m e o episodio 5 (ver mais abaixo).



Premissas e quando quebram:

\- Imagem sempre 640x480: quebra no episodio 5.

\- Falhas do detector curtas (espera 3): rajadas longas fazem bola\_vista

&#x20; piscar.

\- Camera a 0,45 m e caixa justa na bola: se mudar, a distancia sai errada.



Pendente: testar reescalar as caixas do episodio 5 e medir o tamanho real

das falhas do detector.





\# DESAFIOS 2 A 5



\[PREENCHER]





\# DIARIO DE USO DE IA



Usei o Claude do inicio ao fim (nao tinha experiencia com Git e programacao).



\- Aceitei, depois de medir: geometria da camera; altura de 0,45 m (a IA

&#x20; estimou 0,44 m, conferi no enunciado e usei o oficial, mesmo com o

&#x20; resultado um pouco pior).



\- Rejeitei: descartar as caixas fora de 640x480. Piorou lado (98,8% para

&#x20; 93,6%) e bola\_vista (96,0% para 93,4%). Revertido; a tentativa continua no

&#x20; historico do Git.



\- Erros da IA que peguei: propos duas mudancas de uma vez (nao dava para

&#x20; isolar o efeito, entao medi cada uma separada); previu que lado e perto

&#x20; sofreriam com a espera, mas so perto sofreu e so com espera 0; o erro medio

&#x20; de 0,09 m apos o descarte parecia melhor, mas so cobria 94% dos quadros.



\- Minha contribuicao: levantei a hipotese de que o estado desatualizado

&#x20; prejudicava o sistema, decidi reverter o descarte e exigi um teste por vez.





\# O QUE MAIS VOCE ENCONTROU?



\- Episodio 5, t = 15,1 a 29,9 s: 47 quadros com caixa fora da imagem (x\_max

&#x20; ate 1259,6; nos outros episodios, no maximo 626,9) e razao largura/altura

&#x20; de cerca de 1,33 (normal: 1,0). Hipotese: o detector usou uma imagem de

&#x20; 1280x720 nesse trecho (2x na horizontal, 1,5x na vertical). E inferencia

&#x20; minha; o enunciado diz 640x480. Esses quadros explicam os maiores erros de

&#x20; distancia entre 1,0 e 1,6 m.



\- O erro medio pode enganar: excluir quadros dificeis melhora o numero sem

&#x20; melhorar a solucao. Comparo sempre com a cobertura.



\- O detector perde cerca de 5% dos quadros com a bola visivel (729

&#x20; deteccoes em 767).



DESAFIO 2 --------------------------------------------------------------------------------------------------------------------------------



Como rodar:



&#x20;   pip install -r requirements.txt

&#x20;   python conferir.py 2



Resultado (antes e depois):



&#x20;   Versao            acerto   quedas                   atraso    alarmes falsos

&#x20;   Kit (baseline)     93,6%   6/6 (lado errado em 1)   +0,26 s   0

&#x20;   Final              95,5%   6/6 (lado errado em 1)   +0,10 s   0



O que mudei (3 decisoes):



1\. Angulo de inclinacao no lugar de "|ax| > 6 m/s2".

&#x20;  O kit so olha ax e exige 20 leituras seguidas (0,4 s): o atraso vem dessa

&#x20;  espera (cai 0,02 s por amostra a menos), mas menos amostras fazem um

&#x20;  esbarrao virar "queda". Um tombo faz az cair para perto de zero; um esbarrao

&#x20;  curto, nao. Uso atan2(-ax, az): entra em queda acima de 60 graus

&#x20;  (definicao do enunciado).



2\. Histerese: entra em queda a 60 graus, sai a 20 graus.

&#x20;  O rotulo so termina quando o robo acaba de levantar (angulo de 5 a 23 graus

&#x20;  no fim das quedas). Sair aos 60 deixava o acerto em 93,1%; saindo aos 20,

&#x20;  95,6%. Escolhi 20 e nao 5 (96,6%) porque o robo pode terminar de levantar

&#x20;  levemente inclinado e ficaria preso em "caido". Custo: \~0,5 ponto.



3\. Persistencia de 0,10 s, em segundos (nao em leituras).

&#x20;  Assim nao depende de a IMU ser 50 Hz. O valor 0,10 s e uma escolha de

&#x20;  prudencia (alarme falso pesa mais que atraso), nao de otimizacao: o ruido

&#x20;  nao decide o valor. Custa +0,04 s em relacao a 0,06 s.



Entregavel: graficos/desafio2\_comparacao.png (tempo para detectar x alarmes

falsos). O kit varia AMOSTRAS; o angulo varia o limite de entrada.

\- Kit: so reduz os alarmes com 20 ou mais amostras (+0,26 s), e esbarroes de

&#x20; 1 s ainda o enganam (27 de 29 com 20 amostras).

\- Angulo: entre 55 e 60 graus, 0 alarmes com +0,07 a +0,10 s. Abaixo de 50

&#x20; graus os alarmes disparam.

\- Escolhi 60 graus pelo enunciado, nao pelo ponto onde a curva quebra.



Confiabilidade da curva (comentario pedido no enunciado):

\- Sao so 6 quedas em 3 episodios.

\- Os dados do kit nao tem nenhum alarme falso: com o kit, 0 alarmes em todos

&#x20; os valores de AMOSTRAS (1 a 30). Sem simulacao nao da para comparar regras.

\- Os esbarroes foram simulados por mim (pulso de +8 ou +12 m/s2 em ax, por 0,4

&#x20; ou 1,0 s, com az inalterado). Isso favorece o angulo por construcao, e o

&#x20; ponto onde a curva "quebra" depende dessas escolhas (mudou quando a

&#x20; persistencia passou de 0,06 para 0,10 s). Vale como comparacao entre regras,

&#x20; nao como medida do robo real.



Robustez (testa\_robustez.py):

\- Margem: com o robo em pe, |angulo| maximo = 28,5 graus (limite: 60).

\- Taxa 50 / 25 / 10 Hz: acerto e alarmes iguais; atraso sobe (+0,06 / +0,08 /

&#x20; +0,10 s com 0,06 s de persistencia): limitado pelo intervalo entre leituras.

\- Ruido branco ate 3 m/s2: 0 alarmes, 6/6 quedas. Em 5 m/s2, \~0,2 alarme por

&#x20; repeticao. O acerto por leitura cai com ruido (95,6% -> 93,9% em 3 m/s2);

&#x20; hipotese nao testada: a saida aceita 1 unica leitura abaixo de 20 graus.



Onde falha e premissas:

\- Queda do ep. 3 (t = 40,34 s): rotulada caido\_costas, mas ax (-9,67) e gy

&#x20; (+74) sao iguais as quedas para frente. Pela fisica, ax negativo e tombo para

&#x20; frente. Nao ajustei o codigo a esse rotulo; ele custa 243 leituras (teto de

&#x20; acerto \~97,1%).

\- Premissas: eixos do enunciado (x frente, z cima, az \~ +9,8 em pe); IMU fixa

&#x20; no tronco; se o robo terminar de levantar a mais de 20 graus, fica preso em

&#x20; "caido" (nao ha tempo maximo).

\- O angulo vem so do acelerometro; durante o tombo rapido a aceleracao

&#x20; dinamica o torna aproximado. Nao uso o giroscopio.

