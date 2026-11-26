# Projeto Financeiro

Projeto desenvolvido durante a disciplina de Programação Orientada a Objetos, utilizando Python. A proposta é aplicar os conceitos estudados em cada módulo em um sistema financeiro, trabalhando com receitas, despesas, categorias, contas, orçamentos, estratégias e lançamentos.

## MÓDULO 2

### Perguntas

**No Fechamento, os lançamentos originais foram copiados ou referenciados? Por quê?**

Resposta: Foram referenciados (`self.lancamentos = lancamentos`). A classe Fechamento serve apenas para ler e somar os valores das movimentações, sem precisar criar outra lista de lançamentos.

**Conciliação virou uma classe própria ou um método de Fechamento? Por quê?**

Resposta: No meu projeto, a classe Conciliação foi substituída por Orçamento, que é independente de Fechamento. Enquanto Fechamento reúne os saldos gerais, Orçamento gerencia os limites por categoria.

**O que acontece quando não há lançamentos no período, ou quando a conciliação não bate?**

Resposta: Quando não há lançamentos, o sistema inicializa a lista vazia (`[]`) e os métodos de cálculo retornam `0.0`, sem travar nem gerar erros. No meu caso, quando o orçamento estoura o limite, a classe informa o estouro retornando `True` no método `estourou_limite()` e apresenta valores negativos em `valor_restante()`.

---

## MÓDULO 3

**As estratégias de rendimento, juros e correção monetária usam interfaces separadas ou a mesma interface?**

Eu escolhi deixar cada uma com sua própria interface, porque, apesar de todas serem usadas em cálculos financeiros, cada uma tem uma função diferente. O rendimento calcula quanto um valor pode render, os juros calculam o aumento de um valor ao longo do tempo e a correção monetária serve para atualizar valores.

Assim, fica mais fácil entender o código e adicionar novas regras sem misturar tudo em uma classe só.

**Onde a estratégia escolhida fica guardada?**

No caso do cupom, a estratégia de desconto fica guardada dentro da própria classe Cupom. Dessa forma, cada cupom tem sua regra de desconto e pode utilizá-la enquanto estiver dentro da validade.

Nas outras estratégias, criei classes separadas para cada tipo de cálculo. Assim, posso utilizar a regra necessária de acordo com a situação, sem precisar alterar as outras classes.

**Que nova regra eu conseguiria adicionar sem editar as classes que já existem?**

Eu poderia criar uma nova estratégia de juros, uma forma diferente de rendimento ou outro tipo de correção monetária. Para isso, seria necessário criar uma nova classe seguindo a interface correspondente, sem precisar modificar as estratégias que já estão funcionando.

### Adaptação para o projeto financeiro

Como os exemplos dos capítulos envolviam descontos, cupons e frete, precisei adaptar essas ideias para o meu projeto. O desconto representa um abatimento financeiro, o cupom funciona como um benefício com prazo de validade e o conceito de frete foi adaptado para o cálculo de taxas de operações financeiras.

A ideia foi aproveitar os conceitos estudados nos capítulos e aplicá-los ao projeto que eu já vinha desenvolvendo, em vez de criar um sistema de loja separado.

---

## MÓDULO 4

### Perguntas

**Em cada caso (leitor, importador, exportador), você usou Simple Factory ou Factory Method? O que te fez escolher?**

Usei Simple Factory para escolher leitores e importadores. Para os exportadores, usei Factory Method, pois a classe base define o fluxo e as subclasses criam os documentos de formas diferentes.

**Nos seus serviços, o que é injetado e o que ainda é criado internamente? Por quê?**

O serviço recebe as fábricas de leitores e importadores e o exportador pelo construtor. Dessa forma, não precisa criar essas dependências diretamente.

**Onde está sua raiz de composição? Que colaborador você conseguiria substituir hoje sem editar nenhum serviço?**

A raiz de composição reúne as dependências necessárias para a aplicação funcionar. Na implementação inicial, ficava em `ecommerce/aplicacao.py`, na função `montar_aplicacao()`. Na estrutura atual, essa responsabilidade foi integrada ao `ecommerce/composicao/container.py`.

Nos testes, consigo substituir os colaboradores por objetos falsos sem precisar alterar o serviço.

### Adaptação para o projeto financeiro

Os leitores trabalham com arquivos de lançamentos financeiros, como CSV e JSON. Os importadores foram adaptados para reconhecer formatos de registros de diferentes bancos. Já os exportadores geram relatórios financeiros em CSV e HTML.

---

## MÓDULO 5

### Organização do projeto

Neste módulo, organizei melhor a estrutura do projeto, separando as responsabilidades em diferentes partes.

- `ecommerce/dominio/`: contém as classes e regras principais do sistema financeiro.
- `ecommerce/dominio/repositorios/`: contém a interface que define as operações dos repositórios.
- `ecommerce/aplicacao/`: contém os casos de uso, como cadastrar, consultar, listar, atualizar e remover lançamentos.
- `ecommerce/infraestrutura/`: contém as implementações dos repositórios, utilizando memória e SQLite.
- `ecommerce/composicao/`: contém o Container, responsável por montar e conectar as dependências da aplicação.

**Por que separar o domínio, a aplicação e a infraestrutura?**

Separei essas partes para que cada uma tenha uma responsabilidade. O domínio concentra as regras financeiras, a aplicação organiza as operações do sistema e a infraestrutura cuida de como os dados são armazenados.

Assim, consigo mudar a forma de armazenamento sem precisar alterar as regras de negócio e os casos de uso.

**Qual é a função da interface de repositório?**

A interface define quais operações um repositório precisa oferecer, sem depender de uma implementação específica. Dessa forma, posso utilizar um repositório em memória ou um repositório SQLite mantendo os mesmos contratos.

**Onde acontece a injeção de dependências?**

A injeção acontece nos casos de uso, que recebem o repositório pelo construtor. O Container, localizado em `ecommerce/composicao/container.py`, escolhe a implementação e monta as dependências necessárias.

Também integrei nesse Container o serviço de importação do Módulo 4, reunindo as dependências dos dois módulos em um único ponto de composição.

### Testes

Criei testes automatizados com pytest para verificar as regras do sistema, os casos de uso, os repositórios em memória e SQLite, a arquitetura e as operações de importação e exportação.

Até o momento, o projeto está com **143 testes passando**.

Para executar todos os testes, utilizo:

```bash
python -m pytest -q
```