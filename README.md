\# DESAFIO TECNICO EDROM



Estado: Desafio 1 feito. Desafios 2 a 5: \[PREENCHER].



Como rodar:



&#x20;   pip install -r requirements.txt

&#x20;   python conferir.py 1



Codigo em modelos/, graficos em graficos/. Scripts de analise na raiz:

explorar.py, investigar.py, investigar2.py, grafico\_desafio1.py e

testa\_espera.py.





\# DESAFIO 1: INTERPRETADOR DA BOLA



Nivel atingido: \[PREENCHER]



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

