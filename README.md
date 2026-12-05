# Padrão Adapter: a comanda do Seu Tonho

**Disciplina:** Engenharia de Software II, UniSenac Pelotas
**Aluno:** Leandro Drago Lemes
**Padrão escolhido:** Adapter (categoria: padrões estruturais, GoF)
**Slides:** [`slides.pdf`](slides.pdf)

---

## 1. A história

### Momento 1: personagem e cenário

Seu Tonho tem uma pizzaria de bairro, com forno a lenha, há mais de vinte anos. A cozinha dele funciona como um relógio por causa de uma regra simples: todo pedido vira uma **comanda** no mesmo formato. Em cima, o tamanho. No meio, o sabor. Embaixo, a borda. A comanda vai para o espeto, o pizzaiolo pega a próxima, lê de olho fechado e faz a pizza. Ninguém na cozinha precisa saber se o pedido veio do telefone ou do salão: chega sempre a mesma comanda.

### Momento 2: o problema

Um dia, Seu Tonho entra em um aplicativo de delivery. Os pedidos do app não chegam como comanda: chegam do jeito do app. Códigos no lugar dos nomes, o tamanho no fim da linha, a borda escondida em "adicionais", a observação do cliente em outra tela. A cozinha começa a errar.

E piora conforme a pizzaria cresce. Vem um segundo app, que manda pedidos por um tablet, com outro layout. Depois os clientes começam a pedir por mensagem de áudio no WhatsApp. São três canais, três formatos, e nenhum deles é a comanda da casa. Meia calabresa vira calabresa inteira, borda recheada some, pizza volta.

### Momento 3: a tentativa ingênua

A primeira reação do Seu Tonho é mudar a cozinha. Pendura o tablet em cima da bancada, prende o celular ao lado, coloca um fone para ouvir os áudios enquanto abre a massa e imprime um caderno com o significado dos códigos de cada app.

Funciona por uma semana. Aí o app atualiza o layout e muda os códigos: o caderno não serve mais e a cozinha para de novo. Cada canal novo exige treinar a cozinha de novo, e cada mudança que acontece lá fora, em sistemas que nem são do Seu Tonho, quebra o que acontece aqui dentro. A cozinha virou refém dos aplicativos.

### Momento 4: a virada

Seu Tonho percebe que o problema não está na cozinha nem no app. Os dois funcionam, só não falam a mesma língua. Então ele para de mexer na cozinha e coloca o sobrinho, o Caio, no **balcão**, entre o app e a cozinha.

O trabalho do Caio é um só: quando a cozinha pede a próxima comanda, ele pega o próximo pedido no app, entende o formato do app e escreve uma comanda da casa. A cozinha nem sabe que o app existe. O app nem sabe que a comanda existe.

Quando o WhatsApp cresce, Seu Tonho coloca a Bia do lado do Caio, fazendo a mesma coisa com os áudios. A cozinha não mudou nada. E quando o app troca os códigos, só o Caio precisa aprender de novo.

### Momento 5: a revelação

Isso é o padrão **Adapter**. Ele permite que duas partes com formatos incompatíveis trabalhem juntas sem que nenhuma delas precise mudar: um terceiro elemento fica no meio, recebe o pedido no formato que um espera e traduz para o formato que o outro entende. A ligação entre cada elemento da história e o padrão está na seção 3.

### Momento 6: a moral

O Adapter aparece sempre que um sistema precisa usar algo que já existe, funciona, mas tem uma interface diferente da esperada e não pode (ou não deve) ser alterado: bibliotecas de terceiros, APIs externas e sistemas legados. Vale usar quando você não controla um dos lados. Atrapalha quando você mesmo poderia mudar o código, porque aí ele vira só uma camada a mais. Os detalhes estão nas seções 5 e 6.

---

## 2. Roteiro dos slides

O slide só mostra a cena; a história é contada em voz alta. Tempo previsto: de 10 a 12 minutos.

| Slide | Momento | O que aparece | Palavra | O que contar |
|---|---|---|---|---|
| 1 | 1. Personagem | Fachada da pizzaria à noite, Seu Tonho na porta | (nenhuma) | Apresentar o Seu Tonho, a pizzaria de bairro, o forno a lenha, vinte anos de casa. |
| 2 | 1. Cenário | Cozinha, espeto cheio de comandas iguais, uma comanda em destaque | Comanda | A regra da casa: todo pedido vira a mesma comanda (tamanho, sabor, borda). A cozinha só lê comanda e por isso nunca erra. |
| 3 | 2. Problema | Celular enorme com notificação de pedido; Seu Tonho preocupado | App | Entrou no app de delivery. O pedido chega no formato do app: códigos, ordem diferente, borda em "adicionais". Não parece em nada com a comanda. |
| 4 | 2. Problema piora | Seu Tonho em pânico cercado de celular, tablet, recibo comprido e áudio; pizza queimada | (nenhuma) | Segundo app no tablet, depois áudios no WhatsApp. Três canais, três formatos. Pedidos errados, pizza voltando. |
| 5 | 3. Tentativa ingênua | Cozinha com tablet, celular e áudio pendurados, Seu Tonho de fone lendo um caderno de códigos | (nenhuma) | Ele muda a cozinha para entender cada formato: pendura os aparelhos, decora códigos, ouve áudio abrindo massa. |
| 6 | 3. Por que não se sustenta | Celular atualizando, caderno riscado, Seu Tonho exausto, caixas devolvidas | 3 | O app atualizou e o caderno não serve mais. Três canais, três jeitos de ler, e cada mudança lá fora quebra a cozinha aqui dentro. Cada canal novo é treinar a cozinha de novo. |
| 7 | 4. Virada | Divisão entre "lá fora" e cozinha; Caio no balcão lendo o celular e escrevendo uma comanda | Balcão | Ele para de mexer na cozinha. Coloca o Caio no balcão, no meio do caminho. |
| 8 | 4. Virada funcionando | Celular, Caio, espeto e Seu Tonho feliz com a pizza certa; setas | (nenhuma) | Seguir as setas: a cozinha pede a próxima comanda ao Caio (seta pontilhada), o Caio busca o pedido no app, traduz e entrega uma comanda da casa (setas cheias). A cozinha não sabe que o app existe. |
| 9 | 4. Novo canal | Caio e Bia no balcão, cada um com um canal, as duas comandas iguais no mesmo espeto | Novo | O WhatsApp cresceu: entrou a Bia fazendo o mesmo com os áudios. A cozinha não mudou nada. Se o app mudar os códigos, só o Caio aprende de novo. |
| 10 | 5. Revelação | Caio no centro segurando o celular e a comanda; uma forma azul de um lado e uma laranja do outro | Adapter | "Isso é o padrão Adapter." Ligar cada elemento da história ao padrão (tabela da seção 3). |
| 11 | 6. Software real | Um sistema com encaixes iguais, ligado por adaptadores a três serviços de formatos diferentes | Integrações | Exemplos: gateways de pagamento, frete, sistemas legados, `InputStreamReader` do Java (seção 5). |
| 12 | 6. Moral | Encruzilhada: de um lado um balcão simples, do outro uma pilha de adaptadores emaranhados | Quando? | Quando vale usar e quando atrapalha (seção 6). |
| 13 | Créditos | Nome, disciplina e link do repositório | (livre) | Agradecer e abrir para perguntas. |

---

## 3. Ligação entre a história e o padrão

| Na história | No padrão |
|---|---|
| A cozinha (o pizzaiolo que pega a próxima comanda) | **Cliente** (o código que usa a interface que conhece) |
| A comanda da casa: tamanho, sabor e borda sempre no mesmo lugar | **Alvo** (*Target*): a interface que o cliente espera |
| O pedido do app, no formato do app, que a pizzaria não controla | **Adaptado** (*Adaptee* ou *Service*): a classe útil, porém com interface incompatível |
| O Caio no balcão | **Adaptador** (*Adapter*): implementa a interface do Alvo e guarda uma referência ao Adaptado |
| A cozinha pede a comanda ao Caio; o Caio busca o pedido no app e escreve na comanda | O cliente chama um método do Alvo; o adaptador chama o adaptado e converte o resultado |
| A Bia traduzindo os áudios do WhatsApp | Outro adaptador concreto, para outro adaptado, implementando o mesmo Alvo |
| O app troca os códigos e só o Caio precisa reaprender | Mudanças no adaptado ficam isoladas no adaptador; o cliente não é alterado |
| A cozinha cheia de aparelhos e o caderno de códigos | A solução sem o padrão: o cliente conhece e depende de cada formato externo |

---

## 4. A mesma situação sem o padrão e com o padrão

**Sem o padrão.** A cozinha (o cliente) conhece todos os formatos. Para cada pedido, ela verifica de onde veio: se veio do app A, lê de um jeito; se veio do app B, de outro; se veio do WhatsApp, de um terceiro. O resultado é um código cheio de condicionais dentro da própria cozinha. Cada canal novo obriga a alterar a cozinha, e qualquer mudança no formato de um app quebra a cozinha. A cozinha passa a ter duas responsabilidades (fazer pizza e entender aplicativos) e fica acoplada a sistemas que não são dela.

**Com o padrão.** A cozinha depende apenas da interface `Comanda`. Para cada canal existe um adaptador (`AdaptadorApp`, `AdaptadorWhatsApp`) que implementa `Comanda`, guarda uma referência ao serviço externo e faz a tradução. Canal novo significa um adaptador novo, sem tocar na cozinha. Se o app mudar, só o adaptador dele muda.

Esboço apenas ilustrativo (o trabalho não exige código):

```ts
interface Comanda { tamanho(): string; sabor(): string; borda(): string }

class PedidoDoApp {                 // Adaptado: formato do app, não é nosso
  itens = ["P-GRD", "CAL-1/2", "MUS-1/2"]; adicionais = ["BRD-CHED"]
}

class AdaptadorApp implements Comanda {   // Adaptador
  constructor(private pedido: PedidoDoApp) {}
  tamanho() { return this.pedido.itens[0] === "P-GRD" ? "Grande" : "Média" }
  sabor()   { return "Meia calabresa, meia muçarela" }
  borda()   { return this.pedido.adicionais.includes("BRD-CHED") ? "Cheddar" : "Sem borda" }
}

class Cozinha {                     // Cliente: só conhece Comanda
  fazerPizza(c: Comanda) { /* lê tamanho, sabor e borda */ }
}
```

**Adapter de objeto e Adapter de classe.** O GoF descreve duas formas. No adapter de objeto, o adaptador guarda o adaptado como atributo (composição), que é o caso do Caio: ele consulta o app, não "é" o app. No adapter de classe, o adaptador herda ao mesmo tempo do Alvo e do Adaptado, o que exige herança múltipla (possível em C++, não em Java ou TypeScript com classes). A forma de objeto é a mais usada porque é mais flexível.

---

## 5. Onde aparece em software de verdade

- **Integração com apps de delivery:** o próprio cenário da história. Sistemas de PDV de restaurantes recebem pedidos de várias plataformas e convertem cada uma para o modelo interno de pedido.
- **Gateways de pagamento:** a loja define uma interface `Pagamento` e cria um adaptador para cada provedor (cada um com sua API, nomes de campos e formatos de resposta). Trocar de provedor não muda o carrinho.
- **Sistemas legados:** um sistema antigo que não pode ser reescrito é envolvido por um adaptador que expõe a interface usada pelo sistema novo.
- **Java:** `InputStreamReader` adapta um fluxo de bytes (`InputStream`) para um leitor de caracteres (`Reader`); `Arrays.asList` adapta um array para a interface `List`.
- **Bibliotecas de log:** fachadas de log como o SLF4J usam adaptadores para que a aplicação escreva sempre do mesmo jeito, independentemente da biblioteca de log que está por baixo.

---

## 6. Pontos fortes e pontos fracos

### Pontos fortes

- **Reaproveita o que já existe:** permite usar uma classe útil (de terceiros ou legada) sem alterar o código dela.
- **Responsabilidade única:** a conversão de formato fica isolada no adaptador, separada da regra de negócio do cliente.
- **Aberto para extensão, fechado para modificação:** novos formatos entram com novos adaptadores, sem mexer no cliente.
- **Isola mudanças externas:** quando o serviço externo muda, só o adaptador dele é alterado.
- **Facilita testes:** o cliente pode ser testado com uma implementação falsa do Alvo, e cada adaptador pode ser testado separadamente.

### Pontos fracos

- **Mais classes e mais camadas:** aumenta a complexidade geral do código.
- **Desnecessário quando dá para mudar o código:** se você controla os dois lados, às vezes é mais simples alterar a classe original do que criar uma tradução.
- **Pode perder informação na tradução:** se o Alvo não tem um campo que o Adaptado tem (por exemplo, a observação "sem cebola" e a comanda sem espaço para isso), a informação se perde ou o Alvo precisa ser ampliado.
- **Risco de adaptador "inchado":** quando os formatos são muito diferentes, o adaptador começa a acumular regras de negócio escondidas.
- **Depuração mais indireta:** adaptadores em cadeia dificultam seguir o caminho de uma chamada.

### Quando usar e quando evitar

| Vale usar quando... | Atrapalha quando... |
|---|---|
| Você precisa usar algo que não controla (biblioteca, API externa, legado) | Você pode simplesmente alterar a classe original |
| Vários fornecedores fazem a mesma coisa com interfaces diferentes | Só existe um formato e não há previsão de outros |
| Você quer proteger o seu código de mudanças externas | Os formatos são tão diferentes que a "tradução" vira um sistema inteiro |

---

## 7. Perguntas prováveis (preparação)

**Qual a diferença entre Adapter e Decorator?** O Decorator mantém a mesma interface e acrescenta comportamento. O Adapter muda a interface, sem a intenção de acrescentar comportamento.

**E entre Adapter e Facade?** A Facade cria uma interface nova e simplificada para um conjunto de classes. O Adapter faz uma interface existente se encaixar em outra interface que o cliente já espera.

**E entre Adapter e Proxy?** O Proxy tem a mesma interface do objeto real e controla o acesso a ele. O Adapter tem uma interface diferente da do objeto que ele envolve.

**Por que não mudar a cozinha?** Porque a cozinha funciona, e as mudanças vêm de sistemas externos que a pizzaria não controla. Mudar a cozinha para cada formato acopla o cliente a todos os fornecedores.

**Por que não pedir para o app mudar o formato?** O app não pertence à pizzaria. Na prática, isso equivale a uma biblioteca de terceiros ou a uma API externa: não dá para alterar.

**Um adaptador para todos os canais não resolveria?** Ficaria parecido com a cozinha cheia de condicionais, só que no balcão. Um adaptador por adaptado mantém cada tradução isolada.

---

## 8. Fontes das imagens

Todas as ilustrações dos slides são originais, desenhadas em gráficos vetoriais (SVG) especificamente para este trabalho, com auxílio de IA (Claude, da Anthropic). Não foram usadas imagens, fotos, ícones ou logotipos de terceiros. Os arquivos-fonte das ilustrações estão na pasta [`slides/fonte`](slides/fonte).

---

## 9. Referências

GAMMA, Erich; HELM, Richard; JOHNSON, Ralph; VLISSIDES, John. **Design Patterns: Elements of Reusable Object-Oriented Software**. Addison-Wesley, 1994. Capítulo Adapter, p. 139.

REFACTORING GURU. **Adapter**. Disponível em: https://refactoring.guru/pt-br/design-patterns/adapter.
