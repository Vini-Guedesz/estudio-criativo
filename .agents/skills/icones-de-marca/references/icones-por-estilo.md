# Ícones por estilo: ponto de partida

> Data: 2026-12-22 · Tipo: dados · Status: vigente

**Resumo:** para cada ficha de `03-referencias/estilos/`, como os ícones costumam ser e que valores pôr em `icone` no `marca.json` (grade 24). É hipótese de partida: o logo da marca e a prova com três ícones decidem.

| Estilo | Jeito | Traço | Ponta | Junção | O que dá a cara |
|---|---|---|---|---|---|
| 3D clay | preenchido | | | | volume e sombra macia; renderize em 3D e guarde um SVG simples para tamanho pequeno |
| Art déco | contorno | 1.5 | butt | miter | linha dupla e simetria |
| Bauhaus | preenchido | | | | só círculo, quadrado e triângulo |
| Clean tech | contorno | 2 | round | round | neutro, com um detalhe do logo |
| Colagem | preenchido | | | | silhueta de tesoura, borda irregular |
| Cordel | preenchido | | | | cortes brancos em cunha |
| Doodle | contorno | 2 | round | round | linha tremida, que não fecha direito |
| Editorial | contorno | 1.5 | butt | miter | poucos ícones; número e seta no lugar |
| Emblema vintage | contorno | 2 | butt | miter | hachura e objetos do ofício |
| Flat ilustrado | preenchido | | | | duas ou três cores da marca |
| Glassmorfismo | contorno | 1.5 | round | round | sobre placa translúcida; o vidro fica na placa |
| Gradiente aurora | contorno | 2 | round | round | cor sólida; o gradiente só na versão grande |
| Japandi | contorno | 1.5 | round | round | formas abertas, o mínimo de linhas |
| Luxo escuro | contorno | 1.25 | butt | miter | linha fina e clara; aumente o tamanho mínimo para 32 px |
| Mascote retrô | preenchido | | | | contorno grosso e expressão |
| Memphis | preenchido | | | | cor chapada, contorno e forma solta ao lado |
| Minimalismo suíço | preenchido | | | | pictograma de sinalização |
| Neobrutalismo | contorno | 2.5 | square | miter | dentro de caixa com sombra sólida |
| Orgânico botânico | contorno | 1.5 | round | round | linha desenhada à mão |
| Pixel art | preenchido | | | | quadrados numa grade de 16 ou 24, sem curva |
| Punk zine | preenchido | | | | carimbo falhado ou marcador |
| Retrô anos 70 | contorno | 3 | round | round | curvas gordas, linhas paralelas |
| Risografia | preenchido | | | | duas tintas com encaixe imperfeito |
| Synthwave | contorno | 1.5 | round | round | brilho de néon só na aplicação |
| Tipografia cinética | contorno | 2.5 | butt | miter | seta e sinal gráfico; a letra é o ícone |
| VHS e lo-fi | preenchido | | | | símbolos de aparelho (gravar, tocar) com falha na aplicação |
| Y2K | preenchido | | | | cromado ou bolha; guarde a versão chapada |

Efeito (néon, vidro, cromado, desgaste) entra **na aplicação**. O arquivo mestre é sempre o SVG limpo, que passa no `icones.py conferir`.

O `conferir` só mede traço, ponta e junção nos ícones de contorno. Ícones de várias cores recebem um aviso de cor fixa, que é esperado nos estilos coloridos.
